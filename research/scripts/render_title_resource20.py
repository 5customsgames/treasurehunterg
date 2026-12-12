from pathlib import Path
from PIL import Image,ImageDraw
for name in ['DF941E_7EC000','DF8020_7E2000','DFBB43_7E2000']:
 v=Path('work/emulation/alpha20_title_tiles/decoded_'+name+'.bin').read_bytes();tiles=len(v)//32;out=Image.new('RGB',(16*8,((tiles+15)//16)*8))
 for tile in range(tiles):
  for y in range(8):
   for x in range(8):
    z=sum(((v[tile*32+(bit//2)*16+y*2+bit%2]>>(7-x))&1)<<bit for bit in range(4))
    if z:out.putpixel(((tile%16)*8+x,(tile//16)*8+y),(255,255,255))
 out.resize((out.width*4,out.height*4)).save('work/title_'+name+'.png')
