from pathlib import Path
from PIL import Image,ImageDraw
v=Path('work/emulation/alpha19_small_font_native_dump/snesVideoRam.bin').read_bytes();tiles=list(range(0x290,0x2a0))+list(range(0x310,0x320));out=Image.new('RGB',(16*50,2*90));draw=ImageDraw.Draw(out)
for i,tile in enumerate(tiles):
 img=Image.new('RGB',(8,16))
 for half,t in enumerate((tile-16,tile)):
  for y in range(8):
   for x in range(8):
    z=sum(((v[t*32+(bit//2)*16+y*2+bit%2]>>(7-x))&1)<<bit for bit in range(4))
    if z:img.putpixel((x,half*8+y),(255,255,255))
 x=i%16*50;y=i//16*90;out.paste(img.resize((32,64)),(x,y));draw.text((x,y+68),f'{tile:03X}',fill='white')
out.save('work/save_large_symbols.png')
