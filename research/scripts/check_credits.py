"""Native tiny-font fidelity and both requested replacement credit lines."""
from pathlib import Path
import sys,json,hashlib,copy
sys.path.insert(0,str(Path('outputs/treasure_hunter_fr').resolve()))
import thg_credits as c,thg_title as t,thg_project as p
from thg_lz import decompress
source=Path('work/roms/en.sfc').read_bytes();built=Path('work/treasure_hunter_fr_alpha24_candidate.sfc').read_bytes();original=t.source_map(source);data,n=decompress(built,t.RESOURCE);project=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'));checks=[]
def check(value,name):
 assert value,name
 checks.append(name);print('PASS',name)
def row_pixels(bitmap,row):
 result={}
 for y in range(8):
  for x in range(96):
   tile=row*16+x//8;start=0x1000+tile*32;result[x,y]=sum(((bitmap[start+(b//2)*16+y*2+b%2]>>(7-x%8))&1)<<b for b in range(4))
 return result
points,width=c.layout(source,c.SOURCE_TEXT);left=(96-width)//2;expected={(x+left,y) for x,y in points};old={xy for xy,color in row_pixels(original,0).items() if color}
check(width==80 and expected==old,'The tiny-font renderer reproduces the original THG English Release line pixel-for-pixel')
for identifier,row,text,expected_width in [('T002.message',0,'Traduction Française',74),('T003.message',1,'5CUSTOMS',33)]:
 entry=next(e for e in project['assets'] if e['id']==identifier);assert entry['french']==text;points,width=c.layout(source,text);assert width==expected_width;left=(96-width)//2;expected={(x+left,y) for x,y in points};actual=row_pixels(data,row)
 assert {xy for xy,color in actual.items() if color}==expected and all(color in (0,1) for color in actual.values())
 occupied=[x for x,y in expected];assert abs((min(occupied)+max(occupied))/2-47.5)<=0.5
check(True,'Both requested credit lines have the expected text, centered native pixels and original white color')
shape=c.font(source)['ç'][1];check((1,5) in shape and (0,6) in shape,'The lowercase cedilla is present below the original-style c')
check(built[0x28652:0x28656]==source[0x28652:0x28656] and built[0x28660:0x28664]==source[0x28660:0x28664] and built[0x286e5:0x28710]==source[0x286e5:0x28710],'No logo palette hook or credit-sprite rearrangement is installed')
for name in ['alpha24_credit_text_final','alpha24_credit_text_up']:
 d=Path('work/emulation')/name;v=(d/'snesVideoRam.bin').read_bytes();assert v[0x8000:0x8180]==data[0x1000:0x1180] and v[0x8200:0x8380]==data[0x1200:0x1380]
 check(True,'Native VRAM contains both replacement credit rows: '+name)
minimal=copy.deepcopy(project)
for e in minimal['entries']+minimal['assets']:e['french']=''
for e in minimal['assets']:
 if e['id']=='T002.message':e['french']='Traduction Française'
 if e['id']=='T003.message':e['french']='5CUSTOMS'
result,report=p.build_project(source,minimal);plain=decompress(result,t.RESOURCE)[0]
check(plain[0x1c40:0x1dc0]==original[0x1c40:0x1dc0] and plain[0x1e40:0x1fc0]==original[0x1e40:0x1fc0] and report['translated']==2,'Credit-only customization leaves the original game-choice pixels unchanged')
Path('outputs/treasure_hunter_fr/verification_credits.json').write_text(json.dumps({'checks':checks,'built_sha256':hashlib.sha256(built).hexdigest(),'lines':['Traduction Française','5CUSTOMS'],'widths':[74,33],'font_reference':'Original first THG English Release line, exact existing glyphs reused','logo_enabled':False},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
