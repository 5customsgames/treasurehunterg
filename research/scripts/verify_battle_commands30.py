from pathlib import Path
import sys,json,hashlib,struct
from PIL import Image,ImageChops
sys.path.insert(0,'outputs/treasure_hunter_fr')
import thg_interface as u
from thg_lz import decompress
root=Path('work/emulation');base=Path('work/treasure_hunter_fr_alpha29_candidate.sfc').read_bytes();rom=Path('work/diagnostics/alpha30_battle_commands.sfc').read_bytes();source=Path('work/roms/en.sfc').read_bytes();meta=json.loads(Path('work/battle_commands_probe30.json').read_text(encoding='utf-8'));checks=[]
def check(ok,label):
 assert ok,label
 checks.append(label)
check(hashlib.sha256(rom).hexdigest()==meta['sha256'],'Native prototype matches construction hash')
f,_=decompress(rom,u.FONT);m,_=decompress(rom,u.MAP);oldf,_=decompress(base,u.FONT);oldm,_=decompress(base,u.MAP);sf,_=decompress(source,u.FONT);sm,_=decompress(source,u.MAP)
cols={c for field in meta['fields'] for c in field['columns']};allowed={t*16+i for c in cols for t in [c,c+16] for i in range(16)}
check(all(x==y or i in allowed for i,(x,y) in enumerate(zip(f,oldf))),'Only declared command glyphs and two reserved pairs change')
map_allowed={field['map_offset']+y*64+x for field in meta['fields'] for y in [0,1] for x in range(len(field['columns'])*2)}
check(all(x==y or i in map_allowed for i,(x,y) in enumerate(zip(m,oldm))),'Only three native battle command map entries change')
for t in [0x09,0x0c]:
 check(not any(sf[t*16:(t+1)*16]+sf[(t+16)*16:(t+17)*16]),'Borrowed pair was originally blank '+hex(t))
 check(not any(struct.unpack_from('<H',sm,i)[0]&1023 in [0x200+t,0x210+t] for i in range(0,len(sm),2)),'No original static map reference to blank pair '+hex(t))
check(f[0xc6*16:0xc7*16]==oldf[0xc6*16:0xc7*16] and f[0xd6*16:0xd7*16]==oldf[0xd6*16:0xd7*16],'Original C6/D6 glyph retained for unrelated or opaque consumer')
check(m[0xfb6:0xfb8]==oldm[0xfb6:0xfb8],'Ambiguous tail word atFB6 remains unchanged')
check(all(x==y or u.FONT<=i<u.FONT+u.FONT_CAPACITY or u.MAP<=i<u.MAP+u.MAP_CAPACITY or 0x7fdc<=i<0x7fe0 for i,(x,y) in enumerate(zip(rom,base))),'ROM delta is limited to bitmap resources and checksum, no engine patch')
for field in meta['fields']:
 check(field['width']<=len(field['columns'])*8,field['french']+': complete label fits native field')
 for y in [0,1]:check(tuple(struct.unpack_from('<'+str(len(field['columns']))+'H',m,field['map_offset']+y*64))==tuple(0x2200+c+y*16 for c in field['columns']),field['french']+': native map half '+str(y))
check(meta['font_compressed']<=u.FONT_CAPACITY and meta['map_compressed']<=u.MAP_CAPACITY,'Both compressed resources remain in original allocations')
runs=[]
for name,frames,h in [('alpha30_battle_commands_hold',53520,meta['sha256'])]+[(f'alpha30_battle_select_{i}',53820,meta['sha256']) for i in [2,3,4]]+[(f'alpha30_battle_control_{i}',53820,hashlib.sha256(base).hexdigest()) for i in [2,3,4]]:
 p=root/name;manifest=json.loads((p/'run_manifest.json').read_text());check(manifest['rom_sha256']==h and manifest['exit_code']==0 and manifest['completed_frames']==str(frames),name+': exact native run completed')
 check(hashlib.sha256((p/'run.lua').read_bytes()).hexdigest()==manifest['script_sha256'],name+': Lua provenance hash')
 runs.append({'name':name,'manifest':manifest})
check((root/'alpha30_battle_commands_hold/snesVideoRam.bin').read_bytes()[0xe000:0xf000]==f,'Native command menu VRAM contains exact modified4KiB font')
for i in [2,3]:check(ImageChops.difference(Image.open(root/f'alpha30_battle_select_{i}/frame53800.png'),Image.open(root/f'alpha30_battle_control_{i}/frame53800.png')).getbbox() is None,'After command'+str(i)+' the complete panel equals alpha29 control')
a=Image.open(root/'alpha30_battle_select_4/frame53800.png');b=Image.open(root/'alpha30_battle_control_4/frame53800.png')
check(ImageChops.difference(a.crop((0,208,256,240)),b.crop((0,208,256,240))).getbbox() is None,'End-turn current-actor HUD equals control (Red replaces Blue)')
report={'prototype_sha256':meta['sha256'],'count':len(checks),'checks':checks,'metadata':meta,'runs':runs,'observed_semantics':{'ALLIES':'Party list opens','STATS':'Unit-information/target inspection opens','END TURN':'Active actor passes from Blue to Red'},'limits':['Prototype modifies normal font only; inventory variant pages not rebuilt','Dynamic blank-glyph consumers beyond observed contexts remain to audit','End-turn screenshot has transient actor animation differences; HUD equals control','Japanese references were read through matching template rows and actual primary/secondary font indices, not same EN tile numbers','Not integrated in compiler/editor or released yet']}
Path('work/battle_commands_verification30.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('PASS',len(checks),'battle command prototype checks')
