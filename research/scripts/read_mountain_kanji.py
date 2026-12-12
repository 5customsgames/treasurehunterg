from pathlib import Path
from PIL import Image,ImageDraw
rom=Path('work/roms/jp.sfc').read_bytes();codes=[0x220,0x355,0x301,0x1af,0x1b0,0x18b,0x21f,0x1a5,0x338,0x375,0x218,0x219,0x216,0x217,0x33d,0x296,0x29f,0x107,0x2da,0x2a3,0x39a,0x33e,0x121,0x15d,0x26b,0x153,0x231,0x1d7,0x233,0x1ab,0x12f,0x18d]
out=Image.new('RGB',(16*64,128),'#122232');draw=ImageDraw.Draw(out)
for i,code in enumerate(codes):
 raw=rom[0x109f00+(code-1)*22:0x109f00+code*22];im=Image.new('RGB',(16,11),'#122232')
 for y in range(11):
  row=int.from_bytes(raw[y*2:y*2+2],'little')
  for x in range(16):
   if row & (1<<(15-x)):im.putpixel((x,y),(255,255,255))
 x=i%16*64;y=i//16*64;out.paste(im.resize((48,33),Image.Resampling.NEAREST),(x,y));draw.text((x,y+40),f'{code:03X}',fill='#00ccaa')
out.save('work/mountain_kanji.png')
