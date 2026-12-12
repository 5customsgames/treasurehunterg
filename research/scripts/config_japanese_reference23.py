from pathlib import Path
from PIL import Image
import sys,struct
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
f,_=decompress(Path('work/roms/jp.sfc').read_bytes(),0x2f89be);v=Path('work/emulation/alpha23_config_audit/snesVideoRam.bin').read_bytes();out=Image.new('RGB',(256,128))
for row in range(16):
 for col in range(32):
  word=struct.unpack_from('<H',v,0x8000+row*64+col*2)[0];tile=(word&1023)-512
  if not 0<=tile<256:continue
  for y in range(8):
   for x in range(8):
    z=((f[tile*16+y*2]>>(7-x))&1)|(((f[tile*16+y*2+1]>>(7-x))&1)<<1)
    if z:out.putpixel((col*8+x,row*8+y),(z*85,)*3)
out.resize((1024,512)).save('work/config_japanese_reference23.png')
