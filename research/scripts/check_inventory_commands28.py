import sys,json,hashlib,copy,struct
from pathlib import Path
sys.path.insert(0,str(Path('outputs/treasure_hunter_fr').resolve()))
import thg_project as p,thg_inventory_commands as inv
from thg_lz import decompress
r=Path('work/roms/en.sfc').read_bytes();built=Path('work/treasure_hunter_fr_alpha28_candidate.sfc').read_bytes();report=json.loads(Path('work/treasure_hunter_fr_alpha28_candidate.build.json').read_text());project=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'));checks=[]
def check(value,name):
 assert value,name
 checks.append(name);print('PASS',name)
def reject(fn,name):
 try:fn()
 except ValueError:check(True,name);return
 raise AssertionError(name)
meta=report['inventory_command_details'];old=Path('work/treasure_hunter_fr_alpha24_candidate.sfc').read_bytes()
check(built[0x2f8000:0x2f941e]==old[0x2f8000:0x2f941e],'Normal font resources and pointer table remain alpha24 byte-for-byte')
check(built[0x10497:0x104ad]==r[0x10497:0x104ad] and built[0x12b94:0x12c2c]==r[0x12b94:0x12c2c],'Native font transfer lengths, staging addresses and conversion routine are unchanged')
check(built[0x3f81fe:0x3f8210]==r[0x3f81fe:0x3f8210],'Native author metadata in font bank is preserved')
normal=decompress(built,inv.FONT)[0];variant=built[meta['data_addresses'][0]:meta['data_addresses'][0]+4096]
check(normal==built[meta['data_addresses'][2]:meta['data_addresses'][2]+4096],'Normal raw restore page matches compiled standard font')
for i in [0,2]:
 raw=built[meta['data_addresses'][i]:meta['data_addresses'][i]+4096];converted=bytes(v|(~raw[k+1]&255) if k%2==0 else v for k,v in enumerate(raw))
 check(converted==built[meta['data_addresses'][i+1]:meta['data_addresses'][i+1]+4096],'World conversion page exactly matches native pixel transform '+str(i))
check(all((inv.cpu(x)>>16)&0x40==0 for x in meta['descriptors']),'DMA descriptors live in ROM banks with low-WRAM mirrors')
for address,source in zip(meta['descriptors'],meta['data_addresses']):
 check(built[address:address+11]==bytes.fromhex('01011800100070')+inv.cpu(source).to_bytes(3,'little')+b'\x80','DMA descriptor targets exactly the native4096-byte page '+hex(address))
for off in range(inv.TABLE,inv.TABLE_END,2):
 source=0x10000+(struct.unpack_from('<H',r,off)[0]&32767);target=struct.unpack_from('<H',built,off)[0]
 if source==0x16abd:check(target==0xeabd,'Disabled command pointer unchanged')
 else:
  i=next(i for i,f in enumerate(inv.FIELDS[:10]) if f[2]==source);address=0x10000+(target&32767)
  check(built[address:address+5]==inv._codes(inv.SLOTS[i])+b'\xff','Correct private verb/alias stream '+hex(off))
check(built[0x16a95:0x16ac1]==r[0x16a95:0x16ac1] and built[0x16ac4]==255,'Original verb sources, disabled marker and discard FF are retained')
newmap=decompress(built,inv.MAP)[0];oldmap=decompress(old,inv.MAP)[0];allowed={offset+y*64+i for offset,_ in inv.STATIC.values() for y in (0,1) for i in range(6)}
check(all(a==b or i in allowed for i,(a,b) in enumerate(zip(oldmap,newmap))),'Only declared command references change in compiled menu map')
for row in [e for e in project['assets'] if e['family']=='inventory_commands']:check(inv.validate_text(row['id'],row['french'])[1][0]<=inv.maximum(row['id']),'Full French command fits '+row['id'])
reject(lambda:inv.validate_text('V010.message','W'*10),'Overwide give command rejected')
reject(lambda:inv.validate_text('V000.message','A\nB'),'Multiline command rejected')
reject(lambda:inv.validate_text('V000.message','<F8:06000000>'),'Raw control/jump injection rejected')
reject(lambda:inv.font_helper(0xff8000,0xff800b,0xff9000,0xffa000,b'',0x828000,False),'Descriptor banks without WRAM mirrors are rejected before ROM writes')
no_commands=copy.deepcopy(project)
for row in no_commands['assets']:
 if row['family'] in ('inventory_commands','battle_announcements'):row['french']=''
for row in no_commands['entries']:
 if row.get('family')=='battle_tutorials':row['french']=''
legacy,legacy_report=p.build_project(r,no_commands)
check(legacy==old,'Clearing commands and later battle tutorials reproduces published alpha24 exactly')
partial=copy.deepcopy(project)
for row in partial['assets']:
 if row['family']=='inventory_commands' and row['id']!='V000.message':row['french']=''
partial_rom,partial_report=p.build_project(r,partial);partial_meta=partial_report['inventory_command_details'];pv=partial_rom[partial_meta['data_addresses'][0]:partial_meta['data_addresses'][0]+4096];pn=partial_rom[partial_meta['data_addresses'][2]:partial_meta['data_addresses'][2]+4096]
for i in [1,2,3,5,6,7,8]:
 for dest,source in zip(inv.SLOTS[i],(0x80,0x81)):
  for y in (0,1):check(pv[(dest+y*16)*16:(dest+y*16+1)*16]==pn[(source+y*16)*16:(source+y*16+1)*16],'Unedited USE retains its original pixels '+str(i)+'/'+str(y))
for i,(_,sources) in inv.STATIC.items():
 for dest,source in zip(inv.SLOTS[i],sources):
  for y in (0,1):check(pv[(dest+y*16)*16:(dest+y*16+1)*16]==pn[(source+y*16)*16:(source+y*16+1)*16],'Unedited static command retains its own original pixels '+str(i)+'/'+str(y))
Path('work/alpha28_partial_equip.sfc').write_bytes(partial_rom);Path('work/alpha28_partial_equip.build.json').write_text(json.dumps(partial_report,ensure_ascii=False,indent=2),encoding='utf-8')
Path('outputs/treasure_hunter_fr/verification_commandes_inventaire.json').write_text(json.dumps(dict(checks=checks,built_sha256=hashlib.sha256(built).hexdigest(),limits='Structural, alias and partial-edit checks. Native flows are recorded separately.'),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('PASS',len(checks),'inventory compiler checks')
