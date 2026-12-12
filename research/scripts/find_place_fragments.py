import json,sys
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_codec import encode
v=json.loads(Path('work/place_labels_research_alpha19.json').read_text(encoding='utf-8'))
print([e for e in v['entries'] if e['offset']==0x2472c6])
r=Path('work/roms/en.sfc').read_bytes()
for b in [encode('Aged'),encode('Cave')]:
 hits=[];k=0
 while True:
  i=r.find(b,k)
  if i<0:break
  hits.append(hex(i));k=i+1
 print(b.hex(),hits)
