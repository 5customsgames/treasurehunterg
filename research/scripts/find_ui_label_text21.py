import sys
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_codec import encode
r=Path('work/roms/en.sfc').read_bytes()
for text in ['ITEM','TECHNIQUE','CONFIG','EXIT','BUTTONS','SELECT','RESET','STEREO','MONO','CANCEL','CUSTOM','USE','DROP','TOSS','DEFAULT','MEMORY','NEW','OLD','SOUND','HIT']:
 p=encode(text);hits=[];k=0
 while True:
  a=r.find(p,k)
  if a<0:break
  hits.append(hex(a));k=a+1
 print(text,hits[:12])
