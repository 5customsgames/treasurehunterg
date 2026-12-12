import json,sys
from pathlib import Path
root=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(root.resolve()))
import thg_project as p,thg_codec as c
f=root/'jp_characters.json';d=json.loads(f.read_text(encoding='utf-8'))
codes=[0xbc,0x1d9,0x270,0x125,0x256,0x32f,0x17f,0x204,0x14c,0x222,0xe3,0x285,0x286,0x1f4,0x1d2,0x1d3,0x146,0x147,0x327,0x328,0x329,0x1b6,0x32a,0x32b,0x17d,0x17e,0x180,0x1bc,0x1bd,0x1be,0x1d6,0x1c9,0x1f6,0x32c,0x11e,0x1fa,0x2dd,0x2e4,0x1f7,0x1ba,0x1bb,0x1f8,0x1f9]
chars='飛相吹技連続回貫通先者状態炎混乱正面一直線上周囲HP復ACTMX敵吸取少増加氷十字×列'
assert len(codes)==len(chars)
d['characters'].update({f'{code:03X}':char for code,char in zip(codes,chars)})
f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
project=json.loads((root/'projet_fr.json').read_text(encoding='utf-8'));jp=c.load_rom('work/roms/jp.sfc',True)[1]
for row in project['assets']:
 if row['family']=='abilities':
  row['japanese'],_=c.japanese_view(jp,0xe0000+int.from_bytes(jp[row['pointer_offset']:row['pointer_offset']+2],'little')-0x8000,d['characters'])
  if row['record_id'] not in [5,6,7,13,14,15]:print(row['id'],row['japanese'])
(root/'projet_fr.json').write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
