from pathlib import Path
from PIL import Image
v=Path('work/emulation/alpha21_main_menu_complete/snesVideoRam.bin').read_bytes();r=Path('work/roms/en.sfc').read_bytes()
for base in [0xe000,0x8000]:
 out=Image.new('RGB',(128,96))
 for tile in range(192):
  for y in range(8):
   for x in range(8):
    z=((v[base+tile*16+y*2]>>(7-x))&1)|(((v[base+tile*16+y*2+1]>>(7-x))&1)<<1)
    if z:out.putpixel(((tile%16)*8+x,(tile//16)*8+y),(z*85,)*3)
 out.resize((512,384)).save('work/main_font_'+hex(base)+'21.png')
p=bytes(v[0xe200+y*2] for y in range(8));print('1bpp',p.hex(),hex(r.find(p)))
