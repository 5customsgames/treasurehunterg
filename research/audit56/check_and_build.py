"""Build and verify Alpha 56 (7 final fixes: 4 EN omissions + 3 raw-JP leaks from EN v1.0b2)."""
import argparse
import copy
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = Path('outputs/treasure_hunter_fr')
sys.path.insert(0, str(TOOL))

import thg_audit49 as audit49
import thg_audit55 as audit55
import thg_audit56 as audit56
import thg_codec as codec
import thg_project as compiler


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def verify_build(en, ref_rom, rom, rows, drafts):
    font = compiler.french_font(en)
    inline_n = jump_n = 0
    for cid, row in rows.items():
        start = row['offset']
        end = start + row['length'] - 1
        require(rom[start - 5:start] == ref_rom[start - 5:start], f'En-tête altéré {cid}')
        require(rom[end:end + 4] == ref_rom[end:end + 4], f'Terminateur/suite altéré {cid}')
        raw, _ = compiler.validate_asset(dict(row, french=drafts[cid]), en, font)
        if row['build_support'] == 'event_inline':
            require(rom[start:end] == raw.ljust(end - start, b'\x11'), f'Inline invalide {cid}')
            inline_n += 1
        else:
            require(rom[start:start + 2] == b'\xf8\x06', f'Saut F8:06 absent {cid}')
            target = codec.cpu_to_pc(int.from_bytes(rom[start + 2:start + 5], 'little'))
            require(rom[start + 5:end] == b'\x11' * (end - start - 5), f'Padding invalide {cid}')
            require(rom[target:target + len(raw) + 5] == raw + compiler.jump(end), f'Cible invalide {cid}')
            jump_n += 1
    ips = compiler.make_ips(en, rom)
    require(compiler.apply_ips(en, ips) == rom, 'IPS mismatch')
    return ips, dict(inline=inline_n, jump=jump_n, sha256=sha(rom), ips_sha256=sha(ips), ips_bytes=len(ips))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('english')
    parser.add_argument('out', type=Path)
    parser.add_argument('--project', type=Path, default=TOOL / 'projet_fr.json')
    args = parser.parse_args()
    require(not args.out.exists(), 'Dossier de sortie existe déjà')
    en = codec.load_rom(args.english)[1]

    base = json.loads(args.project.read_bytes())
    rom55, _ = compiler.build_project(en, copy.deepcopy(base))
    exp55 = 'f1602ce69740c04ea8b8e4cae8297641839f7ddb4a90ac55fa4812a43733a781'
    require(sha(rom55) == exp55, f'Régression Alpha55: {sha(rom55)} != {exp55}')
    print('PASS Alpha55 backward-compat:', sha(rom55), flush=True)

    rows = {r['id']: r for r in audit56.sources(en)}
    drafts = json.loads((HERE / 'translations_fr.json').read_bytes())
    require(len(rows) == 7 and set(rows) == set(drafts), 'Lot Alpha56 inattendu')

    existing = [(it['offset'], it['offset'] + it['length'], it['id']) for it in base['entries'] + base['assets'] if it.get('offset') is not None and it.get('length')]
    for cid, r in rows.items():
        s, e = r['offset'], r['offset'] + r['length']
        for a, b, iid in existing:
            require(not (s < b and e > a), f'Chevauchement {cid} avec {iid}')

    project = copy.deepcopy(base)
    audit49.attach(project)
    audit55.attach(project)
    audit56.attach(project)
    font = compiler.french_font(en)
    widths = {}
    selected = {r['id']: r for r in project['assets'] if r['family'] == 'audit56'}
    for cid, text in drafts.items():
        r = selected[cid]
        raw, measured = compiler.validate_asset(dict(r, french=text), en, font)
        widths[cid] = {'bytes': len(raw), 'widths': measured, 'mode': r['build_support']}
        r.update(french=text, status='draft')

    args.out.mkdir(parents=True)
    (args.out / 'projet_fr_alpha56.json').write_text(json.dumps(project, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

    summaries = {}
    for label in ('isolated', 'full'):
        cand = copy.deepcopy(project)
        if label == 'isolated':
            for r in cand['entries'] + cand['assets']:
                if r['id'] not in drafts:
                    r['french'] = ''
        rom, build = compiler.build_project(en, cand)
        ips, summary = verify_build(en, en if label == 'isolated' else rom55, rom, rows, drafts)
        summary.update(translated=build['translated'], checksum_header=build['checksum'])
        summaries[label] = summary
        (args.out / (label + '.ips')).write_bytes(ips)
        (args.out / (label + '.sfc')).write_bytes(rom)
        print(label, summary, flush=True)

    (args.out / 'verification.json').write_text(json.dumps(dict(
        source_en_sha256=sha(en),
        alpha55_backward_compat_sha256=sha(rom55),
        validations=widths,
        builds=summaries,
    ), ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('PASS Alpha56 full build & byte-level verification!')


if __name__ == '__main__':
    main()
