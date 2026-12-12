import sys
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_codec import encode
for text in ['Aged Cave','Aged','Cave']:
 p=encode(text);print(text,p.hex())
 for name in ['work/mesen/Saves/treasure_hunter_fr_alpha19_candidate.srm','work/emulation/alpha19_save_ram_dump/snesWorkRam.bin']:
  v=Path(name).read_bytes();hits=[];start=0
  while True:
   k=v.find(p,start)
   if k<0:break
   hits.append(hex(k));start=k+1
  print(name,hits[:20])
