from pathlib import Path
from PIL import Image,ImageDraw
v=Path('work/emulation/alpha25_first_battle/snesVideoRam.bin').read_bytes();out=Image.new('RGB',(640,640));d=ImageDraw.Draw(out)
for pair in range(8):
 for col in range(16):
  tile=pair*32+col;ox=col*40;oy=pair*80;d.text((ox,oy),f'{tile:02X}',fill='yellow')
  for y in range(16):
   t=tile+(y//8)*16
   for x in range(8):
    z=((v[0xe000+t*16+y%8*2]>>(7-x))&1)|(((v[0xe000+t*16+y%8*2+1]>>(7-x))&1)<<1)
    if z in (2,3):d.rectangle((ox+x*4,oy+14+y*4,ox+x*4+3,oy+17+y*4),fill=(z*85,)*3)
out.save('work/battle_word_font25.png')
