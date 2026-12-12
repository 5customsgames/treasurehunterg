from pathlib import Path
from PIL import Image,ImageDraw
rom=Path('work/roms/jp.sfc').read_bytes();codes=[0x37f,0x380,0x185,0x21e,0x21d,0x235,0x236,0x18c,0x27e,0x1c4,0x1c5,0xc6,0xc7,0x19f,0x16f,0x2c4,0x26d,0x183,0x2f1,0x34f,0x34e,0x337,0x354,0x330,0x2cb,0x14d,0x371,0x25c,0x1ed,0x394,0x1d0,0x2fa]
out=Image.new('RGB',(16*64,128),'#122232');draw=ImageDraw.Draw(out)
for i,code in enumerate(codes):
 raw=rom[0x109f00+(code-1)*22:0x109f00+code*22];im=Image.new('RGB',(16,11),'#122232')
 for y in range(11):
  row=int.from_bytes(raw[y*2:y*2+2],'little')
  for x in range(16):
   if row & (1<<(15-x)):im.putpixel((x,y),(255,255,255))
 x=i%16*64;y=i//16*64;out.paste(im.resize((48,33),Image.Resampling.NEAREST),(x,y));draw.text((x,y+40),f'{code:03X}',fill='#00ccaa')
out.save('work/letter_kanji.png')
