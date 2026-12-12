from pathlib import Path
from PIL import Image,ImageDraw
rom=Path('work/roms/jp.sfc').read_bytes();codes=[0x1f2,0x15d,0x2ad,0x243,0x28f,0x28a,0x368,0x1b4,0x283,0x369,0x2ac,0x367,0x2ae,0x315,0x361,0x2e7,0x362,0x2d2,0x2d3,0x364,0x365,0x363,0x289,0x1ac,0x11a,0x200,0x12a,0x1c3,0x36a,0x36b,0x26c,0x12c]
out=Image.new('RGB',(16*64,128),'#122232');draw=ImageDraw.Draw(out)
for i,code in enumerate(codes):
 raw=rom[0x109f00+(code-1)*22:0x109f00+code*22];im=Image.new('RGB',(16,11),'#122232')
 for y in range(11):
  row=int.from_bytes(raw[y*2:y*2+2],'little')
  for x in range(16):
   if row & (1<<(15-x)):im.putpixel((x,y),(255,255,255))
 x=i%16*64;y=i//16*64;out.paste(im.resize((48,33),Image.Resampling.NEAREST),(x,y));draw.text((x,y+40),f'{code:03X}',fill='#00ccaa')
out.save('work/babel_kanji.png')
