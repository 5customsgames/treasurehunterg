from pathlib import Path
import struct,json,hashlib,sys
from PIL import Image,ImageDraw
sys.path.insert(0,'outputs/treasure_hunter_fr')
from thg_lz import decompress
roms=[Path('work/roms/en.sfc').read_bytes(),Path('work/roms/jp.sfc').read_bytes()]
fields=[('ALLIES','なかま','ALLIÉS',0x244),('STATS','しらべる','EXAMINER',0x2c4),('END TURN','おわり','FIN TOUR',0x344)];rows=[];out=Image.new('RGB',(512,300),'#202020');draw=ImageDraw.Draw(out)
for i,(en,jp,fr,at) in enumerate(fields):
 words=[]
 for n,rom in enumerate(roms):
  f0,_=decompress(rom,0x2f8020);f1,_=decompress(rom,0x2f89be);m,_=decompress(rom,0x2f9bb2)
  refs=[list(struct.unpack_from('<4H',m,at+dy*64)) for dy in [0,1]];words.append(refs)
  im=Image.new('RGB',(32,16));draw.text((n*256,i*100),en+(' EN' if n==0 else ' JP'),fill='yellow')
  for y in range(16):
   for x in range(32):
    w=refs[y//8][x//8];tile=w&1023;data=f0 if tile<0x200 else f1;tile-=0x100 if tile<0x200 else 0x200
    if tile<0:continue
    value=((data[tile*16+y%8*2]>>(7-x%8))&1)|(((data[tile*16+y%8*2+1]>>(7-x%8))&1)<<1)
    im.putpixel((x,y),[(0,0,0),(255,0,0),(40,40,40),(255,255,255)][value])
  out.paste(im.resize((192,96)),(n*256,i*100+10))
 rows.append({'english':en,'japanese':jp,'recommended_french':fr,'template_offset':at,'en_tile_words':words[0],'jp_tile_words':words[1]})
out.save('work/battle_commands_jp_actual30.png')
report={'source_sha256':[hashlib.sha256(r).hexdigest() for r in roms],'rows':rows,'alignment':'Same native menu template offset, actual primary/secondary font indices. Same EN font cell index is NOT a valid Japanese alignment.','extra_font_pairs':[9,12],'preserved_opaque_tail_word':0xfb6,'limits':['Japanese readings manually inspected in actual word reconstruction','Source pairs09/0C are empty and have no source static references; dynamic usage remains to audit']}
Path('work/battle_commands_template_audit30.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('Wrote3 actual JP template references')
