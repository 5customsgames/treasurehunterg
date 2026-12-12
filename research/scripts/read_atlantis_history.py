from pathlib import Path
from PIL import Image,ImageDraw
rom=Path('work/roms/jp.sfc').read_bytes();codes=[0x2e8,0x2eb,0x2ed,0x2ee,0x2ec,0x298,0x299,0x2a7,0x2a8,0x2e9,0x2ea,0x2ef]
out=Image.new('RGB',(16*64,128),'#122232');draw=ImageDraw.Draw(out)
for i,code in enumerate(codes):
 raw=rom[0x109f00+(code-1)*22:0x109f00+code*22];im=Image.new('RGB',(16,11),'#122232')
 for y in range(11):
  row=int.from_bytes(raw[y*2:y*2+2],'little')
  for x in range(16):
   if row & (1<<(15-x)):im.putpixel((x,y),(255,255,255))
 x=i%16*64;y=i//16*64;out.paste(im.resize((48,33),Image.Resampling.NEAREST),(x,y));draw.text((x,y+40),f'{code:03X}',fill='#00ccaa')
out.save('work/atlantis_history_kanji.png')
