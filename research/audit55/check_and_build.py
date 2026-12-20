"""Build and verify Alpha 55 (147 newly recovered untranslated EN strings).

Run from repository root:
  python -B research/audit55/check_and_build.py <en.sfc> <out_dir_under_work>
"""
import argparse
import copy
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = Path('outputs/treasure_hunter_fr')
sys.path.insert(0, str(TOOL))

import thg_audit49 as audit49
import thg_audit55 as audit55
import thg_codec as codec
import thg_project as compiler


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def verify_build(en, ref_rom, rom, rows, drafts):
    counts = Counter()
    inline_n = 0
    jump_n = 0
    tramp_n = 0
    font = compiler.french_font(en)
    occupied = [(r['offset'], r['offset'] + r['length']) for r in rows.values()]
    for cid, row in rows.items():
        start = row['offset']
        end = start + row['length'] - 1
        require(rom[end] == en[end], f'Terminateur altéré {cid}')
        for k in range(start - 5, start):
            if not any(a <= k < b for a, b in occupied):
                require(rom[k] == ref_rom[k], f'En-tête altéré {cid} @ {k:06X}')
        for k in range(end + 1, end + 4):
            if not any(a <= k < b for a, b in occupied):
                require(rom[k] == ref_rom[k], f'Suite altérée {cid} @ {k:06X}')
        raw, _ = compiler.validate_asset(dict(row, french=drafts[cid]), en, font)
        if row['build_support'] == 'event_inline':
            require(rom[start:end] == raw.ljust(end - start, b'\x11'), f'Contenu inline invalide {cid}')
            inline_n += 1
        else:
            # Verify far_stream: either F8:06 jump or 2-byte dictionary trampoline
            if row['length'] >= 6:
                require(rom[start:start + 2] == b'\xf8\x06', f'Saut F8:06 absent {cid}')
                target = codec.cpu_to_pc(int.from_bytes(rom[start + 2:start + 5], 'little'))
                require(rom[start + 5:end] == b'\x11' * (end - start - 5), f'Padding invalide {cid}')
                jump_n += 1
            else:
                op, idx = rom[start], rom[start + 1]
                require(0xE4 <= op <= 0xEC, f'Opcode trampoline invalide {cid} ({op:02X}:{idx:02X})')
                base = 0x3A0000 - (op - 0xE4) * 0x8000
                ptr = int.from_bytes(rom[base + idx * 2:base + idx * 2 + 2], 'little')
                tramp_pc = base + (ptr - 0x8000)
                tramp_raw = rom[tramp_pc:tramp_pc + 6]
                require(tramp_raw[:2] == b'\xf8\x06' and tramp_raw[5] == 0xFF, f'Trampoline invalide {cid}')
                target = codec.cpu_to_pc(int.from_bytes(tramp_raw[2:5], 'little'))
                require(rom[start + 2:end] == b'\x11' * (end - start - 2), f'Padding court invalide {cid}')
                tramp_n += 1
            require(rom[target:target + len(raw) + 5] == raw + compiler.jump(end), f'Cible far_stream invalide {cid}')
        counts[row['category']] += 1
    ips = compiler.make_ips(en, rom)
    require(compiler.apply_ips(en, ips) == rom, 'IPS ne reproduit pas la ROM à l’octet près')
    return ips, dict(
        counts=dict(counts),
        inline=inline_n,
        jump=jump_n,
        trampoline=tramp_n,
        sha256=sha(rom),
        ips_sha256=sha(ips),
        ips_bytes=len(ips),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('english')
    parser.add_argument('out', type=Path)
    parser.add_argument('--project', type=Path, default=TOOL / 'projet_fr.json')
    args = parser.parse_args()
    require(not args.out.exists(), 'Le dossier de sortie existe déjà.')
    en = codec.load_rom(args.english)[1]

    # Verify Alpha 54 backward-compatibility BEFORE attaching Alpha 55
    base_project = json.loads(args.project.read_bytes())
    rom54, build54 = compiler.build_project(en, copy.deepcopy(base_project))
    expected_54 = 'c5116399eab427e3f06f052a89c454d612b1ebd88ea4079e087f2e29bd289ae0'
    require(sha(rom54) == expected_54, f'Régression Alpha54 : {sha(rom54)} != {expected_54}')
    print('PASS Alpha54 backward-compat:', sha(rom54), flush=True)

    rows = {r['id']: r for r in audit55.sources(en)}
    drafts = json.loads((HERE / 'translations_fr.json').read_bytes())
    require(len(rows) == 147 and set(rows) == set(drafts), 'Lot Alpha55 inattendu')

    # Verify zero overlap with all existing catalog entries & assets
    existing_spans = []
    for item in base_project['entries'] + base_project['assets']:
        if item.get('offset') is not None and item.get('length'):
            existing_spans.append((item['offset'], item['offset'] + item['length'], item['id']))
    for cid, r in rows.items():
        s, e = r['offset'], r['offset'] + r['length']
        for a, b, iid in existing_spans:
            require(not (s < b and e > a), f'Chevauchement {cid} avec {iid}')
    sr = sorted(rows.values(), key=lambda x: x['offset'])
    for a, b in zip(sr, sr[1:]):
        require(a['offset'] + a['length'] <= b['offset'], f'Chevauchement interne {a["id"]}/{b["id"]}')

    # Attach & populate Alpha 55 drafts
    project = copy.deepcopy(base_project)
    audit49.attach(project)
    audit55.attach(project)
    font = compiler.french_font(en)
    widths = {}
    selected = {r['id']: r for r in project['assets'] if r['family'] == 'audit55'}
    require(len(selected) == 147, '147 fiches audit55 attendues')
    for cid, text in drafts.items():
        r = selected[cid]
        raw, measured = compiler.validate_asset(dict(r, french=text), en, font)
        widths[cid] = {'bytes': len(raw), 'widths': measured, 'mode': r['build_support']}
        r.update(french=text, status='draft')

    args.out.mkdir(parents=True)
    out_proj = args.out / 'projet_fr_alpha55.json'
    out_proj.write_text(json.dumps(project, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

    summaries = {}
    for label in ('isolated', 'full'):
        cand = copy.deepcopy(project)
        if label == 'isolated':
            for r in cand['entries'] + cand['assets']:
                if r['id'] not in drafts:
                    r['french'] = ''
        rom, build = compiler.build_project(en, cand)
        ips, summary = verify_build(en, en if label == 'isolated' else rom54, rom, rows, drafts)
        require(sum(summary['counts'].values()) == 147, 'Comptage inattendu')
        summary.update(translated=build['translated'], checksum_header=build['checksum'])
        summaries[label] = summary
        (args.out / (label + '.ips')).write_bytes(ips)
        (args.out / (label + '.sfc')).write_bytes(rom)
        print(label, summary, flush=True)

    verif = dict(
        source_en_sha256=sha(en),
        alpha54_backward_compat_sha256=sha(rom54),
        excluded_absorbed_tails=14,
        validations=widths,
        builds=summaries,
        mesen='not_run',
    )
    (args.out / 'verification.json').write_text(json.dumps(verif, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('PASS Alpha55 full build & byte-level verification!')


if __name__ == '__main__':
    main()
