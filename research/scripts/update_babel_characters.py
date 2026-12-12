import json,sys
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');f=r/'jp_characters.json';d=json.loads(f.read_text(encoding='utf-8'));codes=[0x1f2,0x15d,0x2ad,0x243,0x28f,0x28a,0x368,0x1b4,0x283,0x369,0x2ac,0x367,0x2ae,0x315,0x361,0x2e7,0x362,0x2d2,0x2d3,0x364,0x365,0x363,0x289,0x1ac,0x11a,0x200,0x12a,0x1c3,0x36a,0x36b,0x26c,0x12c];chars='博士兵Dr才騎妖悲禁柱張祭語奇々怪研究初隊改宮神実験下基地訳亭息';assert len(codes)==len(chars)
for code,ch in zip(codes,chars):
 key=f'{code:03X}';old=d['characters'].get(key)
 if old and old!=ch:print('Correction',key,old,'=>',ch)
 d['characters'][key]=ch
d['characters']['1B5']='精';d['characters']['1AD']='霊';d['characters'].update({'26C':'葉','36A':'異','36B':'常'});f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
