from pathlib import Path
import sys,json,hashlib,copy,struct
from PIL import Image,ImageChops
sys.path.insert(0,'outputs/treasure_hunter_fr')
import thg_project as p
import thg_battle_banner as b
from thg_lz import decompress
rom=Path('work/roms/en.sfc').read_bytes();built=Path('work/treasure_hunter_fr_alpha29_candidate.sfc').read_bytes();old=Path('work/treasure_hunter_fr_alpha28_candidate.sfc').read_bytes();project=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'));checks=[]
def check(ok,label):
 assert ok,label
 checks.append(label)
def reject(fn,label):
 try:fn()
 except ValueError:check(True,label);return
 raise AssertionError(label)
row=next(e for e in project['assets'] if e['id']==b.IDENTIFIER)
check(row['family']=='battle_banner' and row['category']=='combat_messages' and row['french']=='COMBAT !','Banner is a separate editable combat-message field')
check(row['japanese']=='BATTLE!!' and row['jp_alignment']=='identical_native_bitmap','Japanese original has exactly the same English bitmap')
check(built==Path('work/diagnostics/alpha29_banner_probe.sfc').read_bytes(),'Integrated compiler output equals native-tested prototype byte-for-byte')
check(all(x==y or b.GRAPHICS<=i<b.MAP+b.MAP_CAPACITY or 0x7fdc<=i<0x7fe0 for i,(x,y) in enumerate(zip(old,built))),'Only the two banner resources and checksum differ from released alpha28')
check(built[0x2f8000:0x2f8020]==old[0x2f8000:0x2f8020],'All16 resource pointers are unchanged')
g,gc=decompress(built,b.GRAPHICS);m,mc=decompress(built,b.MAP);og,om=b.source_resources(rom)
check(len(g)==2304 and len(m)==512 and gc<=592 and mc<=114,'Native decompressed sizes and compressed bounds are preserved')
check(g[:32]==og[:32] and g[49*32:]==og[49*32:],'Universal blank tile and all unrelated tail tiles remain unchanged')
owned={((y+3)*32+x+10)*2+j for y in range(4) for x in range(12) for j in range(2)}
check(all(x==y or i in owned for i,(x,y) in enumerate(zip(m,om))),'Only the96x32 banner map rectangle changes')
check(all(struct.unpack_from('<H',m,((i//12+3)*32+i%12+10)*2)[0]==0x800+i+1 for i in range(48)),'All48 cells use row-order tiles with original palette and attributes')
width,pixels=b.layout('COMBAT !');check(width==90 and all(0<=x<96 and 0<=y<32 for x,y in pixels),'Full French label fits native rectangle')
reject(lambda:b.validate_text(b.IDENTIFIER,'W'*20),'Overwide banner text rejected')
reject(lambda:b.validate_text(b.IDENTIFIER,'combat'),'Unsupported lowercase rejected')
reject(lambda:b.validate_text(b.IDENTIFIER,'COMBAT\n!'),'Multiline banner rejected')
reject(lambda:b.validate_text(b.IDENTIFIER,'<F8:1E>COMBAT !'),'Control injection rejected')
check(b.layout('BOÉFGGA')[0]<=96,'Compression overflow fixture is within pixel limit')
reject(lambda:b.build(rom,'BOÉFGGA'),'Real compressed overflow rejected before any ROM write')
for at in [0x2f801a,b.GRAPHICS,b.MAP]:
 tampered=bytearray(rom);tampered[at]^=1;reject(lambda:b.source_resources(tampered),'Source pointer/bitmap tampering rejected at '+hex(at))
for text in ['ÇA !','ÉTAT !','DÉPART !','BATAILLE','COMBAT!','VICTOIRE']:
 _,meta=b.build(rom,text);check(meta['graphics_compressed']<=592 and meta['width']<=96,'Supported independent retouch fits: '+text)
empty=copy.deepcopy(project);next(e for e in empty['assets'] if e['id']==b.IDENTIFIER)['french']=''
check(p.build_project(rom,empty)[0]==old,'Empty banner field reproduces released alpha28 exactly')
next(e for e in empty['assets'] if e['id']==b.IDENTIFIER)['french']='BATTLE!!';check(p.build_project(rom,empty)[0]==old,'Explicit English label restores original bitmap rather than redrawing font')
minimal=copy.deepcopy(project)
for e in minimal['entries']+minimal['assets']:e['french']=''
next(e for e in minimal['assets'] if e['id']==b.IDENTIFIER)['french']='ÇA !';accent,report=p.build_project(rom,minimal)
check(accent==Path('work/alpha29_banner_accent_only.sfc').read_bytes() and report['translated']==1,'Accented banner builds independently of all other translations')
check(report['font_codes']==[] and accent[0x109f00:0x10b100]==rom[0x109f00:0x10b100],'Banner accent never modifies the unrelated dialog font')
root=Path('work/emulation');native=root/'alpha29_banner_french';control=root/'alpha29_banner_source';other=root/'alpha29_banner_accent_corrected'
for directory,h in [(native,hashlib.sha256(built).hexdigest()),(other,hashlib.sha256(accent).hexdigest())]:
 manifest=json.loads((directory/'run_manifest.json').read_text());check(manifest['rom_sha256']==h and manifest['exit_code']==0 and manifest['completed_frames']=='52520',directory.name+': exact native ROM completed')
 check(hashlib.sha256((directory/'run.lua').read_bytes()).hexdigest()==manifest['script_sha256'],directory.name+': executed Lua hash identified')
v=(native/'snesVideoRam.bin').read_bytes();cv=(control/'snesVideoRam.bin').read_bytes();check(v[:2304]==g and v[0xf000:0xf200]==m,'Native VRAM contains exact compiled graphics and map')
check(v[2304:0xf000]+v[0xf200:]==cv[2304:0xf000]+cv[0xf200:],'All VRAM outside the two resource regions equals control')
for filename in ['snesCgRam.bin','snesSpriteRam.bin']:check((native/filename).read_bytes()==(control/filename).read_bytes(),'Native '+filename+' unchanged')
a=Image.open(native/'frame52500.png');c=Image.open(control/'frame52500.png');aa=a.copy();cc=c.copy();aa.paste((0,0,0),(80,63,176,95));cc.paste((0,0,0),(80,63,176,95));check(ImageChops.difference(aa,cc).getbbox() is None,'Screenshot outside banner equals native control pixel-for-pixel')
# Infer each original palette class from native output, then independently compare
# all alternate accented glyph pixels, including cedilla at the last bitmap row.
classes={i:set() for i in range(4)}
for y in range(32):
 for x in range(96):classes[pixels.get((x,y),0)].add(a.getpixel((80+x,63+y)))
check(all(len(classes[i])==1 for i in [1,2,3]),'Every foreground palette class maps to one native pixel color; zero remains transparent')
colors={key:next(iter(value)) for key,value in classes.items() if key};_,ap=b.layout('ÇA !');actual=Image.open(other/'frame52500.png')
check(max(y for x,y in ap)==29,'Cedilla stays above native actor sprites without losing its hook')
check(all(actual.getpixel((80+x,63+y))==colors[value] for (x,y),value in ap.items()),'Every accented foreground pixel including full cedilla appears in native output')
check(all(actual.getpixel((80+x,63+y))==a.getpixel((80+x,63+y)) for y in range(32) for x in range(96) if (x,y) not in ap and (x,y) not in pixels),'Shared transparent pixels preserve native background and sprites')
full=Path('work/emulation/alpha29_banner_full_battle');baseline=Path('work/emulation/alpha28_combined_battle_native');manifest=json.loads((full/'run_manifest.json').read_text())
check(manifest['rom_sha256']==hashlib.sha256(built).hexdigest() and manifest['exit_code']==0 and manifest['completed_frames']=='54820','Combined announcement/inventory/tutorial scenario completes on exact candidate')
for filename in ['snesVideoRam.bin','snesSpriteRam.bin','snesCgRam.bin']:check((full/filename).read_bytes()==(baseline/filename).read_bytes(),'After battle initialization '+filename+' equals alpha28 control')
for filename in ['inventory_exit_dp.jsonl','announcement_center_registers.jsonl']:
 traces=[json.loads(line) for line in (full/filename).read_text().splitlines()];check(bool(traces) and all(t['preserved'] for t in traces),'Existing native helper preservation remains valid: '+filename)
prior=json.loads(Path('work/projet_fr_before_banner29.json').read_text(encoding='utf-8'));oldrows={e['id']:e['french'] for e in prior['entries']+prior['assets']};check(all(e['french']==oldrows[e['id']] for e in project['entries']+project['assets'] if e['id'] in oldrows),'All previous French edits survived catalog refresh')
report={'candidate_sha256':hashlib.sha256(built).hexdigest(),'count':len(checks),'checks':checks,'font_sha256':hashlib.sha256(Path('outputs/treasure_hunter_fr/battle_banner_font.json').read_bytes()).hexdigest(),'limits':['Native first encounter announcement and accented isolated renderer tested','Other encounter types and full-game playthrough remain unverified','Full scenario screenshot54800 has transient actor/scene animation differences; terminal VRAM/OAM/palette match control','Font is bundled pixel data; Windows font/Pillow used only in authoring research']}
Path('outputs/treasure_hunter_fr/verification_bandeau_combat29.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('PASS',len(checks),'combat banner checks')
