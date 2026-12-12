from pathlib import Path
from PIL import Image,ImageDraw
rom=Path('work/roms/jp.sfc').read_bytes();codes=[0x347,0x23e,0xd1,0x10c,0x10d,0x397,0x398,0x347,0x2fc,0x372,0x373,0x2e0,0x2e2,0x25f,0x260,0x3bd]
out=Image.new('RGB',(16*64,64),'#122232');draw=ImageDraw.Draw(out)
for i,code in enumerate(codes):
 raw=rom[0x109f00+(code-1)*22:0x109f00+code*22];im=Image.new('RGB',(16,11),'#122232')
 for y in range(11):
  row=int.from_bytes(raw[y*2:y*2+2],'little')
  for x in range(16):
   if row & (1<<(15-x)):im.putpixel((x,y),(255,255,255))
 out.paste(im.resize((48,33),Image.Resampling.NEAREST),(i*64,0));draw.text((i*64,40),f'{code:03X}',fill='#00ccaa')
out.save('work/rouen_kanji2.png')

