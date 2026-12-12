import sys
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress;from thg_codec import REVERSE
font,_=decompress(Path('work/roms/en.sfc').read_bytes(),0x162fd9)
def width(ch):
 if ch==' ':return 3
 if ch=='.':return 3
 tile=REVERSE[ch]+0x4e;bits=0
 for y in range(8):bits|=font[tile*32+y*2]
 xs=[x for x in range(8) if bits&(128>>x)]
 return max(xs)-min(xs)+2
for text in ['Nouvelle partie','Nouv. partie','Nouv. jeu','Continuer','Charger','NEW GAME','CONTINUE']:print(text,sum(width(c) for c in text),[width(c) for c in text])
