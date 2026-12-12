import sys,struct,json
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
r=Path('work/roms/en.sfc').read_bytes();d,_=decompress(r,0x2f9bb2)
for row in range(len(d)//64):
 words=struct.unpack_from('<32H',d,row*64);a=[f'{i}:{w:04X}' for i,w in enumerate(words) if 0x240<=w&1023<=0x2df]
 if a:print(f'{row*64:03X}', ' '.join(a))
