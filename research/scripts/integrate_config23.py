from pathlib import Path
p=Path('outputs/treasure_hunter_fr/thg_interface.py');s=p.read_text(encoding='utf-8');needle=')\nPATTERNS = {';fields="""    ('U004.message', 'CURSOR', (0xC0,0xC1,0xC2), (0xC0,0xC1,0xC2,0x4F), (), 'Curseur des réglages'),
    ('U005.message', 'BATTLE', (0xCD,0xCE,0xCF), (0xCD,0xCE,0xCF), (), 'Contexte du curseur : combat'),
    ('U006.message', 'MENU', (0xA4,0xA5,0xA6), (0xA4,0xA5,0xA6), (), 'Contexte du curseur : menus'),
    ('U007.message', 'RESET', (0x4C,0x4D,0x4E), (0x4C,0x4D,0x4E), (), 'Replacer le curseur au début'),
    ('U008.message', 'SAVE', (0x8E,0x8F), (0xA0,0xA1,0xA2,0xA3), (), 'Mémoriser la position du curseur'),
    ('U009.message', 'BUTTONS', (0x44,0x45,0x46,0x47), (0x44,0x45,0x46,0x47), (), 'Touches : les 24 premiers pixels servent aussi au singulier'),
    ('U010.message', 'DEFAULT', (0x8B,0x8C,0x8D), (0x8B,0x8C,0x8D), (), 'Commandes de base'),
    ('U011.message', 'CUSTOM', (0x6D,0x6E,0x6F), (0x6D,0x6E,0x6F), (), 'Commandes personnalisées'),
    ('U012.message', 'SOUND', (0xAB,0xAC,0xAD), (0xAB,0xAC,0xAD), (), 'Réglage du son'),
    ('U013.message', 'STEREO', (0x60,0x61,0x62,0x63), (0x60,0x61,0x62,0x63), (), 'Son stéréo'),
    ('U014.message', 'MONO', (0x65,0x66,0x67), (0x65,0x66,0x67), (), 'Son monophonique'),
""";assert needle in s;s=s.replace(needle,fields+needle,1)
s=s.replace('def glyph(ch):','def glyph(ch, compact=False):').replace('    pattern = PATTERNS[base]','    pattern = (\'101\',\'111\',\'111\',\'101\',\'101\',\'101\',\'101\') if compact and base == \'M\' else PATTERNS[base]')
s=s.replace('def layout(text):','def layout(text, compact=False):').replace('    cursor = 1','    cursor = 0 if compact else 1').replace('width, shape = glyph(ch)','width, shape = glyph(ch, compact)')
s=s.replace('width, _ = layout(text)','width, _ = layout(text, identifier in CONFIG_IDS)')
s=s.replace('def paint(font, text, columns):\n    _, points = layout(text)','def paint(font, text, columns, compact=False):\n    _, points = layout(text, compact)')
s=s.replace('paint(font,text,columns)','paint(font,text,columns,identifier in CONFIG_IDS)')
needle='    result = []\n    for address,data,capacity';s=s.replace(needle,"""    if any(row['id']=='U004.message' and row['french']!='CURSOR' for row in selected):
        # Preserve every existing static reference to the original blank pair.
        for offset in range(0,len(tilemap)-1,2):
            word=struct.unpack_from('<H',tilemap,offset)[0]
            if word & 1023 in (0x24F,0x25F):
                replacement=0x264 if word & 1023 == 0x24F else 0x274
                struct.pack_into('<H',tilemap,offset,(word & ~1023)|replacement)
    result = []
    for address,data,capacity""")
s+='''

CONFIG_IDS = frozenset(f'U{i:03d}.message' for i in range(4,15))
CONFIG_SOURCE = 0x1D3F5
CONFIG_END = 0x1D43C
CONFIG_OPERANDS = (0x155D9,0x155DE)
CONFIG_SIGNATURE = bytes.fromhex('a9f58dd718a9d38dd818a9838dd918')
CONFIG_ORIGINAL = bytes.fromhex('a1a2a311aeafb011116d6e6f11118f9000a1a2a31195969711116d6e6f11118f90006566676811111111118c8d8e11117e7f80009c9d9e111111111111767778111171727374ff')


def config_stream(rom, selected):
    rows={r['id']:r for r in selected if r['id'] in CONFIG_IDS}
    if not rows:return None
    if rom[0x155D8:0x155E7]!=CONFIG_SIGNATURE or rom[CONFIG_SOURCE:CONFIG_END]!=CONFIG_ORIGINAL:
        raise ValueError('Flux ou pointeur des réglages incompatible.')
    data=CONFIG_ORIGINAL
    if 'U004.message' in rows and rows['U004.message']['french']!='CURSOR':
        data=data.replace(bytes.fromhex('a1a2a311'),bytes.fromhex('a1a2a370'))
    if 'U008.message' in rows and rows['U008.message']['french']!='SAVE':
        # Existing MEMORY tiles provide four cells without moving option columns.
        data=data.replace(bytes.fromhex('8f9000'),bytes.fromhex('9192939400'))
    return data
'''
s=s.replace('for tile in (0x22,0x27,0x2B,0x32,0x37,0x3B):','for tile in (0x22,0x27,0x2B,0x32,0x37,0x3B,0x4F,0x5F,0x64,0x74):')
s=s.replace("note=f'Commande graphique : maximum", "note=f'Commande graphique : maximum")
p.write_text(s,encoding='utf-8')
p=Path('outputs/treasure_hunter_fr/thg_project.py');s=p.read_text(encoding='utf-8');needle='        resources=thg_interface.build(rom,interface)';s=s.replace(needle,"""        config_stream=thg_interface.config_stream(rom,interface)
        if config_stream is not None:
            config_body=near_menu.allocate(len(config_stream))
            result[config_body:config_body+len(config_stream)]=config_stream
            config_pointer=pc_to_cpu(config_body)&0xFFFF
            for operand,value in zip(thg_interface.CONFIG_OPERANDS,(config_pointer&255,config_pointer>>8)):
                if any(p<=operand<p+n for p,n in protected_writes):
                    raise ValueError('Chevauchement du pointeur des réglages.')
                result[operand]=value;protected_writes.append((operand,1))
            protected_writes.append((config_body,len(config_stream)))
"""+needle);p.write_text(s,encoding='utf-8')
import sys,json
sys.path.insert(0,str(Path('outputs/treasure_hunter_fr').resolve()));import thg_interface as u
r=Path('work/roms/en.sfc').read_bytes();p=Path('outputs/treasure_hunter_fr/projet_fr.json');d=json.loads(p.read_text(encoding='utf-8'));rows=u.entries(r)[4:]
for row,text in zip(rows,['CURSEUR','COMBAT','MENU','DÉBUT','MÉMOIRE','TOUCHES','BASE','PERSO','SON','STÉRÉO','MONO']):row.update(french=text,status='draft')
assert not any(e['id']=='U004.message' for e in d['assets']);d['assets'].extend(rows);p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Integrated11 editable configuration labels; candidate build next')
