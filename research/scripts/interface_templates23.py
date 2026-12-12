from pathlib import Path
from PIL import Image
import sys,struct
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
r=Path('work/roms/en.sfc').read_bytes();f,_=decompress(r,0x2f89be);m,_=decompress(r,0x2f9bb2);out=Image.new('RGB',(256,512))
for i in range(len(m)//2):
 word=struct.unpack_from('<H',m,i*2)[0];tile=(word&1023)-512
 if not 0<=tile<256:continue
 for y in range(8):
  for x in range(8):
   z=((f[tile*16+y*2]>>(7-x))&1)|(((f[tile*16+y*2+1]>>(7-x))&1)<<1)
   if z:out.putpixel((i%32*8+x,i//32*8+y),(z*85,)*3)
out.resize((512,1024)).save('work/interface_templates23.png')
