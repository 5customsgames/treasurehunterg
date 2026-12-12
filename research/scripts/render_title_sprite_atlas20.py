from pathlib import Path
from PIL import Image
v=Path('work/emulation/alpha20_title_oam/snesVideoRam.bin').read_bytes()
for base in [0x4000,0x8000]:
 out=Image.new('RGB',(128,64))
 for tile in range(128):
  for y in range(8):
   for x in range(8):
    z=sum(((v[base+tile*32+(bit//2)*16+y*2+bit%2]>>(7-x))&1)<<bit for bit in range(4))
    if z:out.putpixel(((tile%16)*8+x,(tile//16)*8+y),(255,255,255))
 out.resize((512,256)).save('work/title_sprite_font_'+hex(base)+'.png')
