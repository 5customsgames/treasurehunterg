from pathlib import Path
from PIL import Image,ImageDraw
v=Path('work/emulation/alpha25_inventory_actions_jp/snesVideoRam.bin').read_bytes();j=Path('work/roms/jp.sfc').read_bytes();out=Image.new('RGB',(480,480));draw=ImageDraw.Draw(out)
for i,off in enumerate(range(0x16a95,0x16ac5,4)):
 draw.text((0,i*40+10),f'{off:06X}',fill='yellow')
 for col,c in enumerate(j[off:off+3]):
  if c==0x11:continue
  n=c-1;tile=(n&15)+((n&0xfff0)*2)+0x180
  for y in range(16):
   t=tile+(y//8)*16
   for x in range(8):
    z=((v[0xc000+t*16+y%8*2]>>(7-x))&1)|(((v[0xc000+t*16+y%8*2+1]>>(7-x))&1)<<1)
    if z==3:draw.rectangle((100+col*24+x*3,i*40+y*2,102+col*24+x*3,i*40+y*2+1),fill='white')
out.save('work/inventory_jp_labels25.png')
w=Path('work/emulation/alpha25_inventory_actions_audit/snesWorkRam.bin').read_bytes();print('mode18E7',hex(w[0x18e7]),'flags',hex(w[0x18e3]))
