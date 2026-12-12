from pathlib import Path
from PIL import Image,ImageDraw
import sys
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
r=Path('work/roms/en.sfc').read_bytes();f,_=decompress(r,0x2f89be);out=Image.new('RGB',(640,640));d=ImageDraw.Draw(out)
for pair in range(8):
 for col in range(16):
  tile=pair*32+col;ox=col*40;oy=pair*80
  d.text((ox,oy),f'{tile:02X}',fill='yellow')
  for y in range(16):
   t=tile+(y//8)*16
   for x in range(8):
    z=((f[t*16+y%8*2]>>(7-x))&1)|(((f[t*16+y%8*2+1]>>(7-x))&1)<<1)
    if z:d.rectangle((ox+x*4,oy+14+y*4,ox+x*4+3,oy+17+y*4),fill=(z*85,)*3)
out.save('work/interface_atlas23.png')
