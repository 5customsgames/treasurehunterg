import sys,json,struct
from pathlib import Path
from PIL import Image,ImageDraw
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
rom=Path('work/treasure_hunter_fr_alpha19_candidate.sfc').read_bytes();font_ptr=struct.unpack_from('<H',rom,0x160010)[0];font,_=decompress(rom,0x160000+font_ptr-0x8000);ptr=struct.unpack_from('<H',rom,0x160012)[0];data,_=decompress(rom,0x160000+ptr-0x8000);project=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'));rows=[r for r in project['assets'] if r['family']=='place_labels'];out=Image.new('RGB',(1080,7*86+35),'#181c24');draw=ImageDraw.Draw(out);draw.text((10,8),'Apercu des tuiles francaises des sauvegardes - ne remplace pas un test de chaque lieu en jeu',fill='white')
for i,row in enumerate(rows):
 words=struct.unpack_from('<16H',data,i*32);img=Image.new('RGB',(64,16),'black')
 for pos,word in enumerate(words):
  tile=word&1023
  for y in range(8):
   for x in range(8):
    z=sum(((font[tile*32+(bit//2)*16+y*2+bit%2]>>(7-x))&1)<<bit for bit in range(4))
    if z:img.putpixel(((pos%8)*8+x,(pos//8)*8+y),(225,225,225))
 x=(i%4)*270+10;y=(i//4)*86+35;draw.text((x,y),row['id']+' - '+row['canonical_french'],fill='#b5c5df');out.paste(img.resize((192,48)),(x,y+20))
out.save('outputs/treasure_hunter_fr/apercu_lieux_fr.png')
