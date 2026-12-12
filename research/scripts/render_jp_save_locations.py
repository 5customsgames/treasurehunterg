import sys,struct
from pathlib import Path
from PIL import Image,ImageDraw
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
rom=Path('work/roms/jp.sfc').read_bytes();font,n=decompress(rom,0x162fd9);data=Path('work/save_location_tilemap_jp.bin').read_bytes();print('font',len(font),n)
out=Image.new('RGB',(4*270,7*90));draw=ImageDraw.Draw(out)
for i in range(28):
 words=struct.unpack_from('<16H',data,i*32);img=Image.new('RGB',(64,16))
 for pos,word in enumerate(words):
  tile=word&1023
  for y in range(8):
   for x in range(8):
    value=sum(((font[tile*32+(bit//2)*16+y*2+bit%2]>>(7-x))&1)<<bit for bit in range(4));img.putpixel(((pos%8)*8+x,(pos//8)*8+y),(value*17,)*3)
 x=(i%4)*270;y=(i//4)*90;draw.text((x,y),str(i),fill='white');out.paste(img.resize((256,64)),(x,y+18))
out.save('work/save_location_jp_contact.png')
