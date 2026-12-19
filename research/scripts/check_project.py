"""Independent build checks against exact source bytes, aliases and IPS records."""
import copy,hashlib,json,sys,struct
from pathlib import Path
sys.path.insert(0,str(Path('outputs/treasure_hunter_fr').resolve()))
import thg_codec as c
import thg_project as p
import thg_bases

base=c.load_rom('work/roms/en.sfc')[1]
project=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'))
result,report=p.build_project(base,project)
checks=[]
def record(name):checks.append(name);print('PASS',name)

empty=copy.deepcopy(project)
empty['bottom_bar_pv']=False
for row in empty['entries']+empty['assets']:row['french']=''
assert p.build_project(base,empty)[0]==base
record('A project with no translations reproduces all 4 MiB byte-for-byte')

# Parse the emitted IPS independently, rather than calling builder routines to apply it.
patch=p.make_ips(base,result);applied=bytearray(base);i=5
assert patch[:5]==b'PATCH'
while patch[i:i+3]!=b'EOF':
 offset=int.from_bytes(patch[i:i+3],'big');length=int.from_bytes(patch[i+3:i+5],'big');i+=5
 assert length>0
 applied[offset:offset+length]=patch[i:i+length];i+=length
assert i+3==len(patch) and applied==result
record('Independent IPS application reproduces the built ROM exactly')

allowed=bytearray(len(base))
for start,n in report['allowed_write_spans']:allowed[start:start+n]=b'\1'*n
outside=[i for i,(a,b) in enumerate(zip(base,result)) if a!=b and not allowed[i]]
assert not outside,outside[:10]
record('Every changed byte is inside a declared text, pointer, glyph or checksum span')

complement,checksum=struct.unpack_from('<HH',result,0x7fdc)
# Mirror thg_project.py: the checksum covers the text build (placeholder FF FF 00 00
# while summing). The cinema patches (intro/credits) are applied AFTER it, exactly as
# in the validated manual merge (merge_patch_alpha33.py / thg_alpha33.sfc 4da69526).
text_only=copy.deepcopy(project);text_only.pop('intro',None);text_only.pop('credits',None)
text_result,_=p.build_project(base,text_only)
assert complement^checksum==65535
assert struct.unpack_from('<HH',text_result,0x7fdc)==(complement,checksum)
probe=bytearray(text_result);probe[0x7fdc:0x7fe0]=b'\xff\xff\x00\x00'
assert sum(probe)&0xffff==checksum
record('SNES checksum matches the text build; cinema patches are applied after it, as in the validated merge')
if report.get('cinema'):
    cinema_spans=report['cinema']['writes']
    cinema_outside=[i for i in range(len(result)) if result[i]!=text_result[i] and not any(a<=i<a+n for a,n in cinema_spans)]
    assert not cinema_outside,[(hex(i),) for i in cinema_outside[:10]]
    record('Every cinema byte differs from the text build only inside the declared cinema spans')

def expand(rom,pc,depth=0):
 # Model the native fixed WRAM expansion buffer and absolute jumps, rather
 # than treating dictionary expansions as recursive function calls. A jump
 # to the original FF terminates the whole event, not just the child word.
 ram={};out=bytearray();visited=0;pc=c.pc_to_cpu(pc)
 def read(address):
  if address>>16 in (0x7e,0x7f):return ram.get(address,255)
  return rom[c.cpu_to_pc(address)]
 while visited<20000:
  visited+=1;v=read(pc);pc+=1
  if v in (254,255):return bytes(out)
  if v==248:
   sub=read(pc);n=c.COMMAND_LENGTH[sub]
   args=bytes(read(pc+j) for j in range(n+1))
   if sub==6:pc=int.from_bytes(args[1:],'little');continue
   out.extend(bytes((248,))+args);pc+=n+1;continue
  if v in (253,251,250,249) or 0xe4<=v<=0xf7:
   index=read(pc);pc+=1
   if v in (253,251,250,249):
    table={253:0x300000,251:0x302000,250:0x304000,249:0x306000}[v]
   else:table=0x308000+(0xf7-v)*0x8000
   ptr=int.from_bytes(rom[table+index*2:table+index*2+2],'little')
   target=(table&~0x7fff)+ptr-0x8000
   end=rom.index(255,target,(table&~0x7fff)+0x8000)
   body=rom[target:end]+b'\xf8\x06'+pc.to_bytes(3,'little')
   assert len(body)<256
   for j,value in enumerate(body):ram[0x7ef7c0+j]=value
   pc=0x7ef7c0;continue
  if v==252:out.extend((v,read(pc)));pc+=1;continue
  out.append(v)
 raise AssertionError('Text loop')

for row in project['entries']:
 if row['french']:assert expand(result,row['offset'])==c.encode(row['french']),row['id']
record('Every translated dialog expands to exactly the requested French glyph/control stream')

def inline_event_end(rom,pc):
 # Independent translation of the actual CF03/FDA0 event-boundary scanner.
 for _ in range(1024):
  value=rom[pc];pc+=1
  if value<0xe2:continue
  if value==0xf8:
   sub=rom[pc];pc+=1
   pc+=struct.unpack_from('<H',rom,0x264c8+sub*2)[0]
  elif value>=0xfe:return pc-1
  else:pc+=1
 raise AssertionError('Inline event scan failed to terminate')

for row in project['entries']:
 if row['french']:
  original_end=row['offset']+row['length']-1
  assert result[original_end]==base[original_end] and inline_event_end(result,row['offset'])==original_end,row['id']
record('Every translated inline slot preserves FE/FF and the original next-event boundary')

five=copy.deepcopy(empty);fixture=next(row for row in five['entries'] if row['id']=='D0A353E')
assert fixture['length']==5;fixture['french']='Test'
five_rom,_=p.build_project(base,five);endpoint=fixture['offset']+4
assert five_rom[endpoint]==255 and inline_event_end(five_rom,fixture['offset'])==endpoint
assert expand(five_rom,fixture['offset'])==c.encode('Test')
record('A five-byte original slot uses a two-byte relay and keeps its terminator')
three=copy.deepcopy(empty);fixture=next(row for row in three['entries'] if row['id']=='D194ACE')
assert fixture['length']==3;fixture['french']='plus tard.'
three_rom,_=p.build_project(base,three);endpoint=fixture['offset']+2
assert three_rom[endpoint]==255 and inline_event_end(three_rom,fixture['offset'])==endpoint
assert three_rom[endpoint+1:endpoint+12]==base[endpoint+1:endpoint+12]
assert expand(three_rom,fixture['offset'])==c.encode('plus tard.')
record('A manually reviewed three-byte FF continuation uses a relay without touching following events')

fe=copy.deepcopy(empty);fixture=next(row for row in fe['entries'] if row['id']=='D0F35D1')
assert fixture['length']==4 and base[fixture['offset']+3]==254
fixture['french']='Vous jouez ?';fe_rom,_=p.build_project(base,fe);endpoint=fixture['offset']+3
assert fe_rom[endpoint]==254 and inline_event_end(fe_rom,fixture['offset'])==endpoint
assert fe_rom[endpoint+1:endpoint+12]==base[endpoint+1:endpoint+12]
assert expand(fe_rom,fixture['offset'])==c.encode('Vous jouez ?')
record('A four-byte FE question uses a relay, preserves FE and leaves following choice events intact')

for row in project['assets']:
 if row.get('family') in ('menu_graphics','place_labels','place_banners','title_graphics','interface_graphics','inventory_commands','battle_announcements','battle_banner','hud_status'):continue
 bank={'battle_units':0x160000,'menu_messages':0x18000}.get(row['family'],0xe0000)
 if row['category']=='combat_messages':bank=0x28000
 actual_pc=row['offset'] if row['pointer_offset'] is None else bank+struct.unpack_from('<H',result,row['pointer_offset'])[0]-0x8000
 actual=expand(result,actual_pc)
 expected=c.encode(row['french']) if row['french'] else expand(base,row['offset'])
 assert actual==expected,(row['id'],actual,expected)
record(f"All {sum(e.get('family') not in ('menu_graphics','place_labels','place_banners','title_graphics','interface_graphics','inventory_commands','battle_announcements','battle_banner','hud_status') for e in project['assets'])} inventory/battle/ability/menu fields match their translation or preserve their own English source")
combat_project=copy.deepcopy(empty)
combat=next(e for e in combat_project['assets'] if e['id']=='C000.message')
combat['french']='<F8:0E> dort.'
combat_rom,_=p.build_project(base,combat_project)
assert expand(combat_rom,combat['offset'])==c.encode(combat['french'])
assert combat_rom[0x2f565:0x2f5e9]==base[0x2f565:0x2f5e9]
other=next(e for e in combat_project['assets'] if e['id']=='C035.message')
assert combat_rom[other['offset']:other['offset']+other['length']]==base[other['offset']:other['offset']+other['length']]
record('A French combat message preserves all 66 native pointers and an untranslated loot message')
for index in range(35,40):
 row=next(e for e in project['assets'] if e['id']==f'C{index:03d}.message')
 assert row['build_support']=='far_stream'
 assert result[row['offset']:row['offset']+2]==b'\xf8\x06'
 assert result[row['offset']+row['length']-1]==255
 assert expand(result,row['offset'])==c.encode(row['french'])
record('All five variable-name loot messages use far streams and preserve their source terminator')
assert base[0xe7d44]==255 and result[0xe7d44]==255
record('The Great Meteo source terminator is never reused as free space')
for ident in ['M031.message','M032.message']:
    choice=next(e for e in project['assets'] if e['id']==ident);end=choice['offset']+choice['length']-1
    assert base[end]==result[end]==254 and inline_event_end(result,choice['offset'])==end
    assert result[end+1:end+12]==base[end+1:end+12]
    assert expand(result,choice['offset'])==c.encode('Oui<F8:00>Non')
record('Both native yes/no streams preserve FE, the option separator and following events')


# Mini Potion's description and battle text originally share one pointer.
assets={row['id']:row for row in project['assets']}
a,b=assets['I081.description'],assets['I081.battle_use']
assert a['offset']==b['offset'] and a['french']
alias_project=copy.deepcopy(project)
next(row for row in alias_project['assets'] if row['id']=='I081.battle_use')['french']=''
alias_result,_=p.build_project(base,alias_project)
assert struct.unpack_from('<H',alias_result,a['pointer_offset'])[0]!=struct.unpack_from('<H',alias_result,b['pointer_offset'])[0]
alias_ptr=struct.unpack_from('<H',alias_result,b['pointer_offset'])[0]
assert expand(alias_result,0xe0000+alias_ptr-0x8000)==expand(base,b['offset'])
record('Editing one shared item field leaves the unedited alias unchanged through a private pointer')

def rejection(name,mutate):
 changed=copy.deepcopy(project);mutate(changed)
 try:p.build_project(base,changed)
 except ValueError:record(name);return
 raise AssertionError('Expected rejection: '+name)

def asset_mutation(identifier,**changes):
 def mutate(project):next(row for row in project['assets'] if row['id']==identifier).update(changes)
 return mutate
rejection('Dynamic enemy alias rejects another actor',asset_mutation('B069.name',french='J. <F8:0C01>'))
rejection('Dynamic enemy alias rejects duplicated commands',asset_mutation('B069.name',french='<F8:0C00><F8:0C00>'))
rejection('Forged asset pointer metadata is rejected',asset_mutation('I081.name',pointer_offset=0))
rejection('Battle names exceeding ten copied bytes are rejected',asset_mutation('B029.name',french='abcdefghijkl'))
rejection('A 100-pixel inventory name that clipped in Mesen is rejected',asset_mutation('I101.name',french='Fruit de vitesse'))
rejection('Missing equipment icons are rejected',asset_mutation('I001.name',french='Dague'))
rejection('Unused quest battle fields cannot be mistaken for real descriptions',asset_mutation('I127.battle_use',french='Test'))
rejection('Reserved menu message zero cannot be translated',asset_mutation('M000.message',french='Test'))
rejection('Five-digit numeric values count toward combat message width',asset_mutation('C023.message',french='M'*24+'<F8:04022C1900>'))
rejection('Dynamic player names count toward menu width',asset_mutation('M006.message',french='<F8:14>'+'M'*26))
rejection('Choice labels exceeding their popup width are rejected',asset_mutation('M031.message',french='MMMMMMMMMM<F8:00>Non'))
def dialog_mutation(identifier,text):
 def mutate(project):next(row for row in project['entries'] if row['id']==identifier)['french']=text
 return mutate
rejection('Variable item names count toward dialog width',dialog_mutation('D09E4C1','<F8:18>'+'M'*20))
rejection('Restored aliases reject another actor index',dialog_mutation('D0FF708','J. <F8:0C01>'))
rejection('Restored aliases reject duplicated name commands',dialog_mutation('D0FF708','<F8:0C00><F8:0C00>'))
rejection('Uncurated dialogs still reject inserted name commands',dialog_mutation('D0FF71D','<F8:0C00>'))
rejection('Restored companion names cannot be swapped',dialog_mutation('D190EA2','<F8:0C03><F8:0C02>'))
rejection('Restored companion names reject an injected jump',dialog_mutation('D190EA2','<F8:0C02><F8:0C03><F8:06008080>'))
rejection('Unsupported characters are rejected',asset_mutation('I081.name',french='Potion ☃'))
import thg_places_banners as pb
banner_row=next(e for e in project['assets'] if e.get('id')=='PB005')
assert banner_row['offset']==0x2472C6
assert banner_row['french']=="Grotte d'Irato" and banner_row['status']=='draft'
assert result[pb.BLOCK:pb.GAP_END]==base[pb.BLOCK:pb.GAP_END]
record('The banner pool 2472A7-247540 is never written while place_banners_active is false, even with 46 French drafts')
assert not report.get('place_banners_pool')
flag_on=copy.deepcopy(project);flag_on['place_banners_active']=True
on_rom,on_report=p.build_project(base,flag_on)
assert on_report['place_banners_pool']['translated']==46
assert on_rom[pb.BLOCK:pb.GAP_END]!=base[pb.BLOCK:pb.GAP_END]
outside=[i for i,(a,b) in enumerate(zip(result,on_rom)) if a!=b and not (pb.BLOCK<=i<pb.GAP_END) and not (0x7fdc<=i<0x7fe0)]
assert not outside,outside[:10]
record('With the flag on, only the banner pool and the checksum change; every other byte is identical')
new_entries=list(pb.decode_block(on_rom,limit=pb.GAP_END).values())
old_entries=list(pb.decode_block(base,limit=pb.GAP_END).values())
assert len(new_entries)==len(old_entries)==47
for index,(oraw,nraw) in enumerate(zip(old_entries,new_entries)):
 draft=pb.FR_DRAFTS.get(f'PB{index:03d}','')
 if draft:assert nraw==bytes(c.REVERSE[ch] for ch in draft)+b'\xff',(index,nraw)
 else:assert nraw==oraw,(index,nraw)
record('The rebuilt pool keeps order, encodes every draft and preserves the untranslated PB044 bytes exactly')
flag_off_copy=copy.deepcopy(flag_on);flag_off_copy['place_banners_active']=False
next(e for e in flag_off_copy['assets'] if e['id']=='PB000')['french']=''
off_rom,_=p.build_project(base,flag_off_copy)
assert off_rom[pb.BLOCK:pb.GAP_END]==base[pb.BLOCK:pb.GAP_END]
record('An empty french field with the flag off still leaves the pool untouched')
rejection('A banner row over sixteen characters is rejected',asset_mutation('PB005',french="Grotte d'Irato XX"))
rejection('A banner row with accents or digits is rejected',asset_mutation('PB005',french='Forêt de Zaza 2'))

# Identité des bases (thg_bases) : reconnaissance US/JP avant tout patch, refus JP et refus
# d'une ROM US corrompue d'un octet ; la ROM US intacte compile (build complet en tête ici).
jp_image=Path('work/roms/jp.sfc').read_bytes()
assert thg_bases.identify(base)['key']=='us','en.sfc doit être identifié comme base US'
assert thg_bases.identify(jp_image)['key']=='jp','jp.sfc doit être identifié comme base JP'
assert thg_bases.identify(base)['sha256']==hashlib.sha256(base).hexdigest()
assert thg_bases.identify(jp_image)['size']==len(jp_image)
record('The US and JP dumps are each identified by SHA256 + CRC32 + header checksum 0x7FDC')
try:p.build_project(jp_image,project)
except ValueError as exc:
 assert 'japonaise' in str(exc),str(exc)
 record('Building on the Japanese base is refused with an explicit educational message')
else:raise AssertionError('La base japonaise doit être refusée')
corrupt=bytearray(base);corrupt[0x1234]^=0x01
try:p.build_project(bytes(corrupt),project)
except ValueError as exc:
 assert 'non reconnue' in str(exc),str(exc)
 record('A US dump with one modified byte is refused as an unknown base')
else:raise AssertionError('La ROM US corrompue doit être refusée')
record('The intact US base still compiles: the full build at the top of this script succeeded')

diagnostic=Path('work/diagnostics');diagnostic.mkdir(exist_ok=True)
font=c.french_font(base)
tests={
 'item_nested':c.encode('Objet : ')+bytes.fromhex('f81652')+c.encode('\nÀ utiliser avec soin.'),
 'battle_nested':c.encode('Ennemi : ')+bytes.fromhex('f8105d')+c.encode('\nNom de combat français.'),
 'ability_nested':c.encode('Technique : ')+bytes.fromhex('f8168b')+c.encode('\nRepousse la cible de 1 case.'),
 'french_font':c.encode('éèêë àâä îï ôö ùûü çœ\nÉÈÊË ÀÂÄ ÎÏ ÔÖ ÙÛÜ ÇŒ'),
}
for name,text in tests.items():
 rom=bytearray(result);where=0x3f1000
 assert rom[where:where+len(text)+5]==b'\xff'*(len(text)+5)
 rom[where:where+len(text)+5]=text+p.jump(0xa1bdd)
 rom[0xa1bc3:0xa1bc8]=p.jump(where)
 for code,raw in font.items():rom[c.FONT+(code-1)*22:c.FONT+code*22]=raw
 (diagnostic/(name+'.sfc')).write_bytes(rom)
for name,field in [('item_description','I081.description'),('item_alias_english','I081.battle_use')]:
 row=assets[field];ptr=struct.unpack_from('<H',alias_result,row['pointer_offset'])[0]
 rom=bytearray(alias_result);rom[0xa1bc3:0xa1bc8]=p.jump(0xe0000+ptr-0x8000)
 (diagnostic/(name+'.sfc')).write_bytes(rom)

verification=dict(checks=checks,source_sha256=hashlib.sha256(base).hexdigest(),
                  built_sha256=hashlib.sha256(result).hexdigest(),patch_sha256=hashlib.sha256(patch).hexdigest(),
                  counts={k:report[k] for k in ('translated','dialog_translated','inventory_translated','bestiary_translated','ability_translated','menu_translated','combat_message_translated','graphics_translated','title_translated','places_translated')},
                  emulator_validation='Separate Mesen diagnostic runs required; these checks do not certify every game screen.')
Path('outputs/treasure_hunter_fr/verification_construction.json').write_text(json.dumps(verification,ensure_ascii=False,indent=2),encoding='utf-8')


