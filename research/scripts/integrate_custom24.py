from pathlib import Path
p=Path('outputs/treasure_hunter_fr/thg_interface.py');s=p.read_text(encoding='utf-8');needle=')\nPATTERNS = {';new="""    ('U015.message', 'SELECT', (0x48,0x49,0x4A), (0x48,0x49,0x4A,0x4B), (), 'Valider : action des touches X et A'),
    ('U016.message', 'HIT', (0xAE,0xAF), (0xAE,0xAF,0x84,0x87), (), 'Attaquer : action de la touche A'),
    ('U017.message', 'DASH', (0x2E,0x2F), (0x2E,0x2F,0x68), (), 'Courir : action de la touche B'),
    ('U018.message', 'CANCEL', (0x69,0x6A,0x6B), (0x69,0x6A,0x6B,0x6C), (), 'Annuler : action de la touche B'),
    ('U019.message', 'SAVE', (0x8E,0x8F), (0x8E,0x8F,0x8A,0xE0), (), 'Terminer la personnalisation des touches'),
""";assert needle in s;s=s.replace(needle,new+needle,1)
s=s.replace('identifier in CONFIG_IDS','identifier in COMPACT_IDS')
s=s.replace('0x4F,0x5F,0x64,0x74):','0x4F,0x5F,0x64,0x74,0x4B,0x5B,0x84,0x94,0x87,0x97,0x68,0x78,0x6C,0x7C,0x8A,0x9A,0xE0,0xF0):')
start=s.index("    if any(row['id']=='U004.message'");end=s.index('    result = []',start)
s=s[:start]+'''    blank_tiles=set()
    extensions={'U004.message':(0x4F,), 'U015.message':(0x4B,), 'U016.message':(0x84,0x87), 'U017.message':(0x68,), 'U018.message':(0x6C,), 'U019.message':(0x8A,0xE0)}
    for identifier,english,*_ in FIELDS:
        if identifier in by_id and by_id[identifier]['french']!=english:
            blank_tiles.update(extensions.get(identifier,()))
    for offset in range(0,len(tilemap)-1,2):
        word=struct.unpack_from('<H',tilemap,offset)[0];tile=(word&1023)-512
        if tile in blank_tiles or tile-16 in blank_tiles:
            replacement=0x264 if tile in blank_tiles else 0x274
            struct.pack_into('<H',tilemap,offset,(word&~1023)|replacement)
'''+s[end:]
s=s.replace("if r['id'] in CONFIG_IDS}","if r['id'] in COMPACT_IDS}")
s=s.replace("if 'U008.message' in rows and rows['U008.message']['french']!='SAVE':","if ('U008.message' in rows and rows['U008.message']['french']!='SAVE') or ('U019.message' in rows and rows['U019.message']['french']!='SAVE'):")
s+='''

CUSTOM_IDS=frozenset(f'U{i:03d}.message' for i in range(15,20))
COMPACT_IDS=CONFIG_IDS|CUSTOM_IDS
CUSTOM_SOURCE=0x1D43F
CUSTOM_END=0x1D475
CUSTOM_OPERANDS=(0x15518,0x1551D)
CUSTOM_SIGNATURE=bytes.fromhex('a93f8dd718a9d48dd818a9838dd918')
CUSTOM_ORIGINAL=bytes.fromhex('11656667111195969711696a6b00116566671111959697001165666711119fa01111696a6b001165666711115f6011117a7b7c008f90ff')


def custom_stream(rom, selected):
    rows={r['id']:r for r in selected if r['id'] in CUSTOM_IDS}
    if not rows:return None
    if rom[0x15517:0x15526]!=CUSTOM_SIGNATURE or rom[CUSTOM_SOURCE:CUSTOM_END]!=CUSTOM_ORIGINAL:
        raise ValueError('Flux ou pointeur de personnalisation incompatible.')
    data=CUSTOM_ORIGINAL
    # Original Japanese distinguishes the two windows; use native digit glyphs.
    data=data.replace(bytes.fromhex('95969711'),bytes.fromhex('95969702'),1)
    data=data.replace(bytes.fromhex('95969700'),bytes.fromhex('9596970300'),1)
    substitutions={
        'U015.message':('696a6b','696a6b6c'),
        'U016.message':('9fa01111','9fa08588'),
        'U017.message':('5f601111','5f607911'),
        'U018.message':('7a7b7c','7a7b7c7d'),
        'U019.message':('8f90ff','8f908bb1ff'),
    }
    originals={field[0]:field[1] for field in FIELDS}
    for identifier,(old,new) in substitutions.items():
        if identifier in rows and rows[identifier]['french']!=originals[identifier]:
            data=data.replace(bytes.fromhex(old),bytes.fromhex(new))
    return data
'''
p.write_text(s,encoding='utf-8')
p=Path('outputs/treasure_hunter_fr/thg_project.py');s=p.read_text(encoding='utf-8');start=s.index('        config_stream=thg_interface.config_stream(rom,interface)');end=s.index('        resources=thg_interface.build(rom,interface)',start)
s=s[:start]+'''        for stream_builder,operands in ((thg_interface.config_stream,thg_interface.CONFIG_OPERANDS),(thg_interface.custom_stream,thg_interface.CUSTOM_OPERANDS)):
            stream=stream_builder(rom,interface)
            if stream is None:continue
            body=near_menu.allocate(len(stream))
            result[body:body+len(stream)]=stream
            pointer=pc_to_cpu(body)&0xFFFF
            for operand,value in zip(operands,(pointer&255,pointer>>8)):
                if any(p<=operand<p+n for p,n in protected_writes):
                    raise ValueError('Chevauchement du pointeur des réglages.')
                result[operand]=value;protected_writes.append((operand,1))
            protected_writes.append((body,len(stream)))
'''+s[end:];p.write_text(s,encoding='utf-8')
import sys,json
sys.path.insert(0,str(Path('outputs/treasure_hunter_fr').resolve()));import thg_interface as u
p=Path('outputs/treasure_hunter_fr/projet_fr.json');d=json.loads(p.read_text(encoding='utf-8'));rows=u.entries(Path('work/roms/en.sfc').read_bytes())[15:];assert not any(x['id']=='U015.message' for x in d['assets'])
for row,text in zip(rows,['VALIDER','ATTAQUE','COURSE','ANNULER','TERMINER']):row.update(french=text,status='draft')
d['assets'].extend(rows);p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Integrated five editable controller actions with private stream allocation')
