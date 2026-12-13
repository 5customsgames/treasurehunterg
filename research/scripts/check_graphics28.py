"""Save/load tilemap integration and malformed codec input checks."""
import sys,struct,json,hashlib,copy
from pathlib import Path
sys.path.insert(0,str(Path('outputs/treasure_hunter_fr').resolve()))
import thg_graphics as g
from thg_lz import decompress,compress_optimal
source=Path('work/roms/en.sfc').read_bytes();built=Path('work/treasure_hunter_fr_alpha28_candidate.sfc').read_bytes();project=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'));checks=[]
def check(value,name):
 assert value,name
 checks.append(name);print('PASS',name)
def reject(fn,name):
 try:fn()
 except ValueError:check(True,name);return
 raise AssertionError(name)
a=g.source_map(source);b,n=decompress(built,g.RESOURCE)
check(len(b)==7314 and n==1469,'Seven French graphic fields fit the original 1490-byte compressed resource')
selected={r['id']:r['french'] for r in project['assets'] if r['family']=='menu_graphics'}
allowed=set()
for field in g.FIELDS:
 ident=field[0];blank=field[3];lines=selected[ident].split('\n')
 for line_index,(bottom,width) in enumerate(g.positions(field)):
  line=lines[line_index] if line_index<len(lines) else ''
  for i,ch in enumerate(line.ljust(width)):
   word=g.glyph(ch,blank)
   for pos,expected in [(bottom+i*2,word),(bottom-64+i*2,word if ch==' ' else word-16)]:
    assert struct.unpack_from('<H',b,pos)[0]==expected
    allowed.update((pos,pos+1))
check(all(x==y or i in allowed for i,(x,y) in enumerate(zip(a,b))),'All decompressed bytes outside the seven graphic fields are unchanged')
# A one-field edit must not change the separate load title or saving label.
p,n=g.build(source,[{'id':'G001.message','french':'Oui'}]);v,_=decompress(p)
check(v[0x1b92:0x1bac]==a[0x1b92:0x1bac] and v[0x1bd2:0x1bec]==a[0x1bd2:0x1bec] and v[0x18a6:0x18bc]==a[0x18a6:0x18bc] and v[0x18e6:0x18fc]==a[0x18e6:0x18fc],'Editing save selection preserves the independent load title and saving label')
check(v[0x1c18:0x1c2c]==struct.pack('<10H',*([0x2200]*10)) and v[0x1c58:0x1c6c]==struct.pack('<10H',*([0x2200]*10)),'Shorter edits clear both halves of all remaining glyphs')
reject(lambda:g.validate_text('G001.message','Très bien'),'Accents absent from the graphic font are rejected')
reject(lambda:g.validate_text('G001.message','A'*14),'Tilemap overflow is rejected')
reject(lambda:g.validate_text('G001.message','A\nB'),'Multiline graphic input is rejected')
reject(lambda:g.build(source,[{'id':f'G{i:03d}.message','french':text} for i,text in enumerate(('Charger jeu','Choisir case','Sauvegarde'))]),'Compressed overflow is rejected before touching the adjacent resource')
check(g.validate_text('G004.message','Confir-\nmer ?')[1]==[56,40],'The two confirmation rows retain independent7/5 character limits')
reject(lambda:g.validate_text('G004.message','Confir-\nmer ?!'),'Confirmation second-row overflow is rejected')
reject(lambda:g.validate_text('G004.message','A\nB\nC'),'A third confirmation row is rejected')
check(g.validate_text('G006.message','Non')[1]==[24],'Three-character Non uses the verified empty tile before the border')
original_vram=Path('work/emulation/alpha19_small_font_native_dump/snesVideoRam.bin').read_bytes()
for ch in "0123456789?!'.,&-:":
 tile=g.glyph(ch,0x2200)&1023
 assert any(original_vram[(tile-16)*32:tile*32]) or any(original_vram[tile*32:(tile+1)*32]),ch
check(True,'All newly exposed large-font symbols have existing native bitmap pixels')
for invalid in [b'',b'\x01',b'\x80',b'\x80\x00\x00']:
 reject(lambda raw=invalid:decompress(raw),'Truncated or invalid-distance LZ input '+invalid.hex()+' rejected')
# Overlapping copy: literal A followed by length130 distance1.
check(decompress(b'\x01A\xff\x00\x00')[0]==b'A'*131,'Native overlapping LZ copies are decoded correctly')
for raw in [b'',b'A',b'A'*1024,bytes(range(256))*2]:
 packed=compress_optimal(raw);assert decompress(packed)[0]==raw
check(True,'Empty, literal, repetitive and full-byte-range LZ streams round-trip')
report={'checks':checks,'built_sha256':hashlib.sha256(built).hexdigest(),'compressed_bytes':1469,'original_capacity':1490,'limitations':'Native save and load labels plus both confirmation selections viewed. SRAM tests are recorded separately. Other menu graphic paths remain uncovered.'}
Path('outputs/treasure_hunter_fr/verification_graphismes.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
