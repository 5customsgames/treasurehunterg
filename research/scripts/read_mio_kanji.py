from pathlib import Path
from PIL import Image,ImageDraw
rom=Path('work/roms/jp.sfc').read_bytes();codes=[0x38d,0x1f1,0x33a,0x246,0x339,0x210,0x276,0x33c,0x151,0x165,0x280,0x33b,0x3b1,0x239,0x29d,0x16b,0x16c,0x308,0x253,0x2af,0x1c7,0x174,0x1a5,0x0e7,0x254,0x284,0x1ad,0x30d,0x36f,0x350,0x2c8,0x36c]
out=Image.new('RGB',(16*64,128),'#122232');draw=ImageDraw.Draw(out)
for i,code in enumerate(codes):
 raw=rom[0x109f00+(code-1)*22:0x109f00+code*22];im=Image.new('RGB',(16,11),'#122232')
 for y in range(11):
  row=int.from_bytes(raw[y*2:y*2+2],'little')
  for x in range(16):
   if row & (1<<(15-x)):im.putpixel((x,y),(255,255,255))
 x=i%16*64;y=i//16*64;out.paste(im.resize((48,33),Image.Resampling.NEAREST),(x,y));draw.text((x,y+40),f'{code:03X}',fill='#00ccaa')
out.save('work/mio_kanji.png')
