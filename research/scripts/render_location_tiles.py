from pathlib import Path
from PIL import Image,ImageDraw
v=Path('work/emulation/alpha19_save_dump/snesVideoRam.bin').read_bytes();out=Image.new('RGB',(16*40,4*48));draw=ImageDraw.Draw(out)
for i,tile in enumerate(range(0x1c0,0x200)):
 img=Image.new('RGB',(8,8))
 for y in range(8):
  for x in range(8):
   color=sum(((v[tile*32+(bit//2)*16+y*2+bit%2]>>(7-x))&1)<<bit for bit in range(4));img.putpixel((x,y),(color*17,)*3)
 x=(i%16)*40;y=(i//16)*48;out.paste(img.resize((32,32)),(x,y));draw.text((x,y+34),f'{tile:03X}',fill='white')
out.save('work/save_location_tiles.png')
