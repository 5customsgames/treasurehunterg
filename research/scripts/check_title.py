"""Expanded title descriptor, preserved CONTINUE/credits and native OAM proof."""
import sys,json,struct,hashlib,copy
from pathlib import Path
sys.path.insert(0,str(Path('outputs/treasure_hunter_fr').resolve()))
import thg_title as t
import thg_project as p
from thg_lz import decompress
source=Path('work/roms/en.sfc').read_bytes();built=Path('work/treasure_hunter_fr_alpha24_candidate.sfc').read_bytes();project=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'));checks=[]
def check(value,name):
 assert value,name
 checks.append(name);print('PASS',name)
def reject(fn,name):
 try:fn()
 except ValueError:check(True,name);return
 raise AssertionError(name)
rows={e['id']:e for e in project['assets'] if e['family']=='title_graphics'}
check(rows['T000.message']['french']=='NOUVEAU JEU' and rows['T001.message']['french']=='CONTINUE','The exact user-requested title wording is retained')
check(t.validate_text('T000.message','NOUVEAU JEU',source)[1]==[87] and t.MAX_WIDTH==96,'The full87-pixel label fits the extended96-pixel area')
original=t.source_map(source);data,n=decompress(built,t.RESOURCE)
allowed=set(range(0x1c40,0x1dc0))|set(range(0x1e40,0x1fc0))|set(range(0x1000,0x1180))|set(range(0x1200,0x1380))
check(all(x==y or i in allowed for i,(x,y) in enumerate(zip(original,data))),'Only the four declared text rows change; other logos, cursor and trailing data are identical')
check(data[0x1e40:0x1f40]!=original[0x1e40:0x1f40],'CONTINUE is redrawn to match the NOUVEAU JEU typeface')
body=0x20000+(built[t.POINTER_LOW]|built[t.POINTER_HIGH]<<8)
descriptor=t.extended_descriptor(source)
check(built[body:body+len(descriptor)]==descriptor and len(descriptor)==43,'The title pointer addresses six native sprite records and their terminator')
check(source[body:body+43]==b'\xff'*43,'The extended sprite list occupies verified unused bank85 space')
check(descriptor[:28]==source[t.DESCRIPTOR:t.DESCRIPTOR+28] and source[t.DESCRIPTOR:t.DESCRIPTOR+29]==built[t.DESCRIPTOR:t.DESCRIPTOR+29],'The four original sprite records and original descriptor are preserved')
check(all(built[i]==source[i] for i in range(0x2881e,0x2882d) if i not in (t.POINTER_LOW,t.POINTER_HIGH)),'Only pointer operands change; title setup opcodes and bank remain intact')
check(n<=t.COMPRESSED_SIZE,'The recompressed sprite bitmap stays inside its original allocation')
reject(lambda:t.validate_text('T000.message','W'*13,source),'Labels beyond96 pixels are rejected')
reject(lambda:t.validate_text('T000.message','NOUVEAU\nJEU',source),'Multiline input is rejected for the single-row title choice')
check(t.needs_extension(source,[rows['T000.message']]) and not t.needs_extension(source,[rows['T001.message']]),'The sprite extension is required only by labels wider than64 pixels')
for name,expected_cursor_y in [('alpha24_credit_text_final',120),('alpha24_credit_text_up',128)]:
 d=Path('work/emulation')/name;v=(d/'snesVideoRam.bin').read_bytes();o=(d/'snesSpriteRam.bin').read_bytes();m=json.loads((d/'run_manifest.json').read_text());assert m['rom_sha256']==hashlib.sha256(built).hexdigest() and m['exit_code']==0
 assert v[0x8c40:0x8dc0]==data[0x1c40:0x1dc0] and v[0x8e40:0x8fc0]==data[0x1e40:0x1fc0]
 records=[tuple(o[i*4:i*4+4]) for i in range(128)]
 assert all((x,120,tile,0x30) in records for x,tile in zip(range(96,192,16),range(0x62,0x6e,2)))
 assert (80,expected_cursor_y,0x60,0x30) in records
check(True,'Native VRAM shows the full bitmap, six OAM sprites and both cursor positions')
# A title-only edit must work independently of place/font translations.
only=copy.deepcopy(project)
for e in only['entries']+only['assets']:e['french']=''
next(e for e in only['assets'] if e['id']=='T000.message')['french']='NOUVEAU JEU'
minimal,report=p.build_project(source,only)
m=decompress(minimal,t.RESOURCE)[0]
check(m[0x1c40:0x1dc0]==data[0x1c40:0x1dc0] and m[0x1e40:0x1fc0]==data[0x1e40:0x1fc0] and m[0x1000:0x1380]==original[0x1000:0x1380] and report['translated']==1,'A title-only edit harmonizes both choices without replacing the original credits')
report={'checks':checks,'built_sha256':hashlib.sha256(built).hexdigest(),'title_width':87,'capacity':96,'descriptor_pc':body,'native_runs':['alpha24_credit_text_final','alpha24_credit_text_up'],'limitations':'Title bitmap and both selections verified; full gameplay remains incomplete.'}
Path('outputs/treasure_hunter_fr/verification_titre.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
