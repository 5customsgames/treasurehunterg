"""Location labels: pointer relocation, all slots, isolation, native VRAM."""
import sys,json,struct,hashlib,copy
from pathlib import Path
sys.path.insert(0,str(Path('outputs/treasure_hunter_fr').resolve()))
import thg_places as p
from thg_lz import decompress
source=Path('work/roms/en.sfc').read_bytes();built=Path('work/treasure_hunter_fr_alpha27_candidate.sfc').read_bytes();project=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'));checks=[]
def check(value,name):
 assert value,name
 checks.append(name);print('PASS',name)
def reject(fn,name):
 try:fn()
 except ValueError:check(True,name);return
 raise AssertionError(name)
ptr=struct.unpack_from('<H',built,p.POINTER)[0];body=0x160000+ptr-0x8000;data,n=decompress(built,body);original=p.source_map(source)
check(body!=p.RESOURCE and 0x160000<=body<body+n<=0x168000 and n>0,'Native AC-bank table points to the expanded French compressed resource')
check(source[body:body+n]==b'\xff'*n,'Relocated labels occupy verified unused source ROM space')
check(built[p.RESOURCE:p.RESOURCE+p.SOURCE_SIZE]==source[p.RESOURCE:p.RESOURCE+p.SOURCE_SIZE],'Original location resource is preserved')
rows=[r for r in project['assets'] if r['family']=='place_labels'];check(len(rows)==28 and all(r['french'] for r in rows),'All 28 populated save locations are independently editable and translated')
for row in rows:
 index=row['record_id'];assert p.source_text(data,index)==row['french'] if '\n' in row['french'] else p.source_text(data,index)==row['french']+'\n'
check(True,'All 28 decompressed labels contain exactly the requested two lines')
check(data[896:]==original[896:],'All four empty reserved slots and the trailing byte remain unchanged')
# A one-field edit must preserve the other27 original labels, not translate them implicitly.
one=[dict(id='P000.name',french='Oui')];packed=p.build(source,one);changed,_=decompress(packed)
check(changed[32:]==original[32:] and p.source_text(changed,0)=='Oui\n','Changing one location preserves all unedited labels and clears stale characters')
reject(lambda:p.validate_text('P000.name','A'*9),'A ninth character on a location row is rejected')
reject(lambda:p.validate_text('P000.name','A\nB\nC'),'A third location row is rejected')
check(p.validate_text('P000.name','Forêt')[1]==[40],'French accents count as one eight-pixel tile each')
reject(lambda:p.validate_text('P000.name','Forêt ☃'),'Unsupported symbols in this independent native font are rejected')
reject(lambda:p.validate_text('P028.name','Vide'),'Unused slots cannot be edited as real locations')
font_source,src_count=decompress(source,p.FONT_RESOURCE)
font_ptr=struct.unpack_from('<H',built,p.FONT_POINTER)[0];font_body=0x160000+font_ptr-0x8000;font,font_count=decompress(built,font_body)
check(font_body!=p.FONT_RESOURCE and source[font_body:font_body+font_count]==b'\xff'*font_count,'French small font is relocated into verified free AC-bank space')
check(font[:0x95*32]==font_source[:0x95*32] and font[0xb8*32:]==font_source[0xb8*32:],'All pre-existing small-font glyphs and trailing resource data are preserved')
check(all(any(font[t*32:(t+1)*32]) for t in p.EXTRA_TILES.values()),'All32 accented letters and the three punctuation tiles are visible bitmaps')
check(built[p.FONT_RESOURCE:p.FONT_RESOURCE+src_count]==source[p.FONT_RESOURCE:p.FONT_RESOURCE+src_count],'Original small-font compressed resource is preserved')
jp=Path('work/roms/jp.sfc').read_bytes();jp_data,jp_n=decompress(jp,p.RESOURCE)
check(all(r['jp_raw_hex']==jp_data[r['record_id']*32:(r['record_id']+1)*32].hex() for r in rows),'Every Japanese reference retains its exact same-index source tile words')
v=Path('work/emulation/alpha19_small_font_native_dump/snesVideoRam.bin').read_bytes()
check(v[0x95*32:0xb8*32]==font[0x95*32:0xb8*32],'Native VRAM contains every added accented letter and punctuation bitmap')
actual=b''.join(v[0xf800+(row*32+18)*2:0xf800+(row*32+26)*2] for row in [8,9])
check(actual==data[:32],'Native save screen VRAM contains the exact French Grotte d\u2019Iraato tile words')
report={'checks':checks,'built_sha256':hashlib.sha256(built).hexdigest(),'resource_pc':body,'compressed_bytes':n,'labels':28,'native_observed':['P000.name'],'native_reference_run':'alpha19_small_font_native_dump','reference_scope':'Native font and P000 tile bytes match final build exactly; unchanged since alpha19','limitations':'Only P000 location encountered naturally; other zones, original map IDs and all playthrough paths remain to verify.'}
Path('outputs/treasure_hunter_fr/verification_lieux.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
