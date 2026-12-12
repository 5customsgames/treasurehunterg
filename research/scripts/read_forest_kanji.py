from pathlib import Path
from PIL import Image,ImageDraw
rom=Path('work/roms/jp.sfc').read_bytes();codes=[0x3a8,0x3a9,0x230,0x21a,0x21b,0x311,0x28c,0x3aa,0x1b5,0x1a3,0x3a4,0x3ab,0x3ac,0x262,0x261,0x263,0x268,0x206,0x357,0x269,0x1a0,0x197,0x3a7,0x356,0x1d0,0x128,0x36d,0x36e,0x35b,0x1f5,0x292,0x232]
out=Image.new('RGB',(16*64,128),'#122232');draw=ImageDraw.Draw(out)
for i,code in enumerate(codes):
 raw=rom[0x109f00+(code-1)*22:0x109f00+code*22];im=Image.new('RGB',(16,11),'#122232')
 for y in range(11):
  row=int.from_bytes(raw[y*2:y*2+2],'little')
  for x in range(16):
   if row & (1<<(15-x)):im.putpixel((x,y),(255,255,255))
 x=i%16*64;y=i//16*64;out.paste(im.resize((48,33),Image.Resampling.NEAREST),(x,y));draw.text((x,y+40),f'{code:03X}',fill='#00ccaa')
out.save('work/forest_kanji.png')
