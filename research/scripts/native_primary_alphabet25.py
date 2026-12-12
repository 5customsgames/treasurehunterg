import sys
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
r=Path('work/roms/en.sfc').read_bytes()
for off in [0x2f8020,0x2f89be]:
 data,n=decompress(r,off);print(hex(off),len(data),n)
v=Path('work/emulation/alpha25_inventory_actions_audit/snesVideoRam.bin').read_bytes()
from PIL import Image,ImageDraw
out=Image.new('RGB',(640,640));d=ImageDraw.Draw(out)
for pair in range(8):
 for col in range(16):
  tile=0x180+pair*32+col;ox=col*40;oy=pair*80;d.text((ox,oy),f'{tile:03X}',fill='yellow')
  for y in range(16):
   t=tile+(y//8)*16
   for x in range(8):
    z=((v[0xc000+t*16+y%8*2]>>(7-x))&1)|(((v[0xc000+t*16+y%8*2+1]>>(7-x))&1)<<1)
    if z==3:d.rectangle((ox+x*4,oy+14+y*4,ox+x*4+3,oy+17+y*4),fill='white')
out.save('work/native_primary_alphabet25.png')
