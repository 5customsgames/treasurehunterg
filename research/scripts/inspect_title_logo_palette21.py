from pathlib import Path
import sys,struct
from PIL import Image
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
im=Image.open(r'G:\Mon Drive\5customs\logo.png');print('alpha bbox',im.getchannel('A').getbbox())
r=Path('work/roms/en.sfc').read_bytes();d,n=decompress(r,0x2fbc55);print('tail',d[-80:].hex());cg=Path('work/emulation/alpha21_title_same_font/snesCgRam.bin').read_bytes()
for p in range(2):
 b=cg[(128+p*16)*2:(144+p*16)*2];print('palette',p,b.hex(),'raw',hex(r.find(b)),'dfbc',hex(d.find(b)))
 for f in Path('work/emulation/alpha21_name_screen').glob('decoded_*.bin'):
  a=f.read_bytes().find(b)
  if a>=0:print(f.name,hex(a))
print('descriptor',r[0x286e5:0x28710].hex())
