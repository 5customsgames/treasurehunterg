"""Reproduce the Alpha54 complete audit draft pass from the Alpha53 sources.
Run at repository root; all generated files stay in a new private work directory.
No ROM or project is overwritten. No emulator verification is implied.
"""
import argparse
import copy
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
import windows as windows54
TOOL = Path('outputs/treasure_hunter_fr')
sys.path.insert(0, str(TOOL))
import thg_audit49 as audit
import thg_codec as codec
import thg_project as compiler

def require(condition, message):
    if not condition:
        raise ValueError(message)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

def repair_metadata(project, en):
    # Existing unreviewed false root; do not promote or translate it.
    row = next(r for r in project['entries'] if r['id'] == 'D2DB3C7')
    ref = codec.Decoder(en).decode(row['offset'], limit=row['length'])
    require(en[row['offset']:row['offset']+row['length']].hex() == row['raw_hex'],
            'Signature D2DB3C7 incompatible')
    if row['english'] != ref['text']:
        require(not row['french'] and row['english']+' ' == ref['text'],
                'Autre divergence D2DB3C7 : ne pas corriger automatiquement')
        require(ref['length'] == row['length'] and ref['controls'] == row['controls']
                and ref['refs'] == row['references'], 'Métadonnées D2DB3C7 incompatibles')
        row['english'] = ref['text']
        return True
    return False

def verify_sources(en, jp, rows):
    trace = (HERE.parent/'audit52/trace_alpha51_windows.lua').read_text(encoding='utf-8')
    ranges = re.findall(r'\{"(D[0-9A-F]+)", (\d+), (\d+)\}',trace)
    old_ids=json.loads((TOOL/'audit_windows51.json').read_bytes())
    expected = {r['id']:(r['offset'],r['length']) for r in rows.values()
                if r['id'] in old_ids}
    require(windows54.manifest(en,jp)==json.loads((TOOL/'audit_windows54.json').read_bytes()),
            'Manifeste Alpha54 non reproductible')
    require(len(ranges)==len(expected) and
            {i:(int(p),int(n)) for i,p,n in ranges} == expected,
            'Plages Alpha52 différentes du catalogue')
    differing_aliases = []
    for row in rows.values():
        start = row['offset']
        body = bytes.fromhex(row['jp_raw_hex'])
        if row['category'] == 'battle_objectives':
            matched = False
            for ptr in range(0x277d3,0x27893,5):
                if 0x18000+int.from_bytes(en[ptr:ptr+2],'little') != start:
                    continue
                require(en[ptr-3:ptr]==jp[ptr-3:ptr], 'Identifiant combat divergent')
                jp_pc=0x18000+int.from_bytes(jp[ptr:ptr+2],'little')
                if jp[jp_pc:jp_pc+len(body)] == body:
                    matched=True
                else:
                    differing_aliases.append({'id':row['id'],'selector':f'{en[ptr-3]:02X}',
                                               'jp_pc':f'{jp_pc:06X}'})
            require(matched, 'Pas de correspondance JP '+row['id'])
        else:
            require(jp[start:start+len(body)]==body, 'Signature JP '+row['id'])
    require({(a['id'],a['selector']) for a in differing_aliases} ==
            {('D027C40','03'),('D027C40','1D')}, 'Variantes JP de combat différentes')
    return differing_aliases

def verify_build(en, rom, rows, drafts):
    counts=Counter()
    aliases=0
    neutral=0
    font=compiler.french_font(en)
    for i, row in rows.items():
        start=row['offset']
        end=start+row['length']-1
        if i not in drafts:
            require(rom[start:end+1]==en[start:end+1], 'Source non retenue modifiée '+i)
            continue
        if i in audit.NUMERIC54:
            require(rom[start:end+4]==en[start:end+4], 'Code numérique modifié '+i)
            neutral+=1
            continue
        raw,_=compiler.validate_asset(dict(row,french=drafts[i]),en,font)
        if row['category']=='event_windows':
            require(rom[start-5:start]==en[start-5:start] and rom[end:end+4]==en[end:end+4],
                    'En-tête ou fin modifiée '+i)
            require(rom[start:end]==raw.ljust(end-start,b'\x11'), 'Fenêtre '+i)
            if i in audit.LAYOUT54:
                require(codec.Decoder(rom).decode(start,limit=row['length'])['text']==drafts[i],
                        'Dictionnaire ou disposition altérée '+i)
        elif row['category']=='event_choices':
            require(rom[start:start+2]==b'\xf8\x06' and rom[end:end+4]==en[end:end+4],
                    'Sélecteur ou saut '+i)
            body=codec.cpu_to_pc(int.from_bytes(rom[start+2:start+5],'little'))
            require(rom[body:body+len(raw)+5]==raw+compiler.jump(end),'Retour FE '+i)
        elif row['category']=='battle_objectives':
            refs=[k for k in range(0x277d3,0x27893,5)
                  if 0x18000+int.from_bytes(en[k:k+2],'little')==start]
            require(bool(refs), 'Aucun alias '+i)
            for k in refs:
                body=0x18000+int.from_bytes(rom[k:k+2],'little')
                require(rom[body:body+len(raw)+1]==raw+b'\xff', 'Alias combat '+i)
                aliases+=1
        counts[row['category']]+=1
    ips=compiler.make_ips(en,rom)
    require(compiler.apply_ips(en,ips)==rom, 'IPS ne reproduit pas la ROM')
    return ips, dict(counts=dict(counts), aliases=aliases, numeric_unchanged=neutral,
                     sha256=sha(rom), ips_sha256=sha(ips), ips_bytes=len(ips))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('english')
    parser.add_argument('japanese')
    parser.add_argument('out',type=Path,help='Nouveau dossier privé sous work/')
    parser.add_argument('--project',type=Path,default=TOOL/'projet_fr.json',
                        help='Projet existant ; aucune retouche n’est écrasée.')
    args=parser.parse_args()
    require(args.out.resolve().is_relative_to(Path('work').resolve()),'Sortie sous work/ uniquement')
    require(not args.out.exists(), 'Le dossier de sortie existe déjà.')
    en=codec.load_rom(args.english)[1]
    jp=codec.load_rom(args.japanese,True)[1]
    rows={r['id']:r for r in audit.sources(en)}
    drafts53=json.loads((HERE.parent/'audit53/translations_fr.json').read_bytes())
    drafts54=json.loads((HERE/'translations_fr.json').read_bytes())
    require(len(drafts53)==66 and len(drafts54)==49 and not set(drafts53)&set(drafts54),
            'Lots Alpha53 et Alpha54 incompatibles')
    drafts=drafts53|drafts54
    require(len(rows)==115 and set(rows)==set(drafts), 'Catalogue ou lot inattendu')
    aliases=verify_sources(en,jp,rows)
    project=json.loads(args.project.read_bytes())
    repaired=repair_metadata(project,en)
    audit.attach(project)
    font=compiler.french_font(en)
    widths={}
    selected={r['id']:r for r in project['assets'] if r['family']=='audit49'}
    for i,text in drafts.items():
        require(i in rows and rows[i]['active'], 'Source non éditable '+i)
        r=selected[i]
        require(not r['french'] or r['french']==text, 'Retouche utilisateur différente : '+i)
        raw, measured=compiler.validate_asset(dict(r,french=text),en,font)
        widths[i]={'bytes':len(raw),'widths':measured}
        if not r['french']:
            r.update(french=text,status='draft')
            if i in audit.NUMERIC54:
                r['note']+=' Chiffres inchangés ; aucune réécriture ROM.'
            if i in audit.LAYOUT54:
                r['note']+=' Disposition conservée, seul Huh? devient Heu?.'
    # The exact release verification does not silently disregard extra user translations.
    require(all(not r['french'] or r['id'] in drafts for r in selected.values()),
            'Le projet contient des retouches audit supplémentaires : fusion manuelle nécessaire.')
    args.out.mkdir(parents=True)
    dump(args.out/'projet_fr_alpha54.json',project)
    summaries={}
    for label in ('isolated','full'):
        candidate=copy.deepcopy(project)
        if label=='isolated':
            for r in candidate['entries']+candidate['assets']:
                if r['id'] not in drafts:
                    r['french']=''
        rom,build=compiler.build_project(en,candidate)
        ips,summary=verify_build(en,rom,rows,drafts)
        require(summary['counts']=={'battle_objectives':26,'event_windows':74,'event_choices':13}
                and summary['numeric_unchanged']==2 and summary['aliases']==39,'Comptage inattendu')
        summary.update(translated=build['translated'],checksum_header=build['checksum'],
                       relocations=len(build['near_announcement_allocations']))
        summaries[label]=summary
        (args.out/(label+'.ips')).write_bytes(ips)
        (args.out/(label+'.sfc')).write_bytes(rom)
        print(label, summary, flush=True)
    dump(args.out/'verification.json',dict(source_en_sha256=sha(en),source_jp_sha256=sha(jp),
         metadata_repaired=repaired,trace_ranges_verified=35,additional_guarded_windows=39,jp_alias_variations=aliases,
         validations=widths,builds=summaries,mesen='not_run'))
if __name__=='__main__':
    main()
