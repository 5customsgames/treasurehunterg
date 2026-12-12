import json
from pathlib import Path
f=Path('outputs/treasure_hunter_fr/jp_characters.json');d=json.loads(f.read_text(encoding='utf-8'));sets=[([0x220,0x355,0x301,0x1af,0x1b0,0x18b,0x21f,0x1a5,0x338,0x375,0x218,0x219,0x216,0x217,0x33d,0x296,0x29f,0x107,0x2da,0x2a3,0x39a,0x33e,0x121,0x15d,0x26b,0x153,0x231,0x1d7,0x233,0x1ab,0x12f,0x18d],'幻俺底封印法修深恋滝壁画識効志仲文山私術口間成隊倒呼覚投祈願感伝'),([0x38d,0x1f1,0x33a,0x246,0x339,0x210,0x276,0x33c,0x151,0x165,0x280,0x33b,0x3b1,0x239,0x29d,0x16b,0x16c,0x308,0x253,0x2af,0x1c7,0x174,0x1a5,0x0e7,0x254,0x284,0x1ad,0x30d,0x36f,0x350,0x2c8,0x36c],'板形支配容残念二悪好退屈絵同造完了我無光不安深屋盛毎然探検迫痛準')]
for codes,chars in sets:
 assert len(codes)==len(chars)
 for code,ch in zip(codes,chars):
  key=f'{code:03X}';old=d['characters'].get(key)
  if old and old!=ch:print('Corrected glyph',key,old,'=>',ch)
  d['characters'][key]=ch
f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=Path('outputs/treasure_hunter_fr/dialog_categories.json');d=json.loads(f.read_text(encoding='utf-8'))
ids=['D0AE71D','D0AE75B','D0AE789','D0AE81F','D0B13A6','D0B13CA','D0B13E9','D0B13FB','D0B1417','D0B144A','D0B14AC','D0B1509','D0B1545','D0B1575','D0B16D8','D0B16FD','D0B170F','D0B172B','D0B175C','D0B17A4','D0B17DE','D0B180A','D0B183D','D0B193E','D0B1958','D0B1983','D0B1995','D0B19B1','D0B19E8','D0B1A36','D0B1A60','D0B1B0F','D0B1B34','D0B1B54','D0B5ABE','D0B5AFF','D0B5B34']
for i in ids:d['categories'][i]='tutorials'
f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('Tutoriels',len(d['categories']))
f=Path('work/check_editor.py');s=f.read_text(encoding='utf-8').replace("('tutorials',79)","('tutorials',116)");f.write_text(s,encoding='utf-8')
