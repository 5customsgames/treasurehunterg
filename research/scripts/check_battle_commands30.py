from pathlib import Path
import sys,json,hashlib,copy,struct
from PIL import Image,ImageChops
sys.path.insert(0,'outputs/treasure_hunter_fr')
import thg_project as p
import thg_interface as u
import thg_inventory_commands as inv
from thg_lz import decompress
rom=Path('work/roms/en.sfc').read_bytes();built=Path('work/treasure_hunter_fr_alpha30_candidate.sfc').read_bytes();base=Path('work/treasure_hunter_fr_alpha29_candidate.sfc').read_bytes();project=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'));meta=json.loads(Path('work/treasure_hunter_fr_alpha30_candidate.build.json').read_text());font=p.french_font(rom);checks=[]
def check(ok,label):
 assert ok,label
 checks.append(label)
def reject(fn,label):
 try:fn()
 except ValueError:check(True,label);return
 raise AssertionError(label)
rows=[e for e in project['assets'] if e['id'] in u.BATTLE_IDS];expected={'U020.message':'ALLIÉS','U021.message':'EXAMINER','U022.message':'FIN TOUR'}
check(len(rows)==3 and {e['id']:e['french'] for e in rows}==expected,'All three complete French commands are independently editable')
check(all(e['category']=='menus' and e['jp_alignment']=='native_template_bitmap' and e['japanese'] for e in rows),'Commands remain in Menus with actual Japanese template references')
check(u.config_stream(rom,rows) is None and u.custom_stream(rom,rows) is None,'Battle-only selections do not create settings/customization streams')
f,fn=decompress(built,u.FONT);m,mn=decompress(built,u.MAP);oldf,_=decompress(base,u.FONT);oldm,_=decompress(base,u.MAP);proto=Path('work/diagnostics/alpha30_battle_commands.sfc').read_bytes()
check(f==decompress(proto,u.FONT)[0] and m==decompress(proto,u.MAP)[0],'Compiler resource pixels/maps exactly match validated prototype')
check(len(f)==4096 and len(m)==4080 and fn<=u.FONT_CAPACITY and mn<=u.MAP_CAPACITY,'Native font/page sizes and both compression capacities preserved')
columns={c for spec in u.FIELDS if spec[0] in u.BATTLE_IDS for c in spec[3]};allowed={t*16+i for c in columns for t in [c,c+16] for i in range(16)}
check(all(x==y or i in allowed for i,(x,y) in enumerate(zip(f,oldf))),'All unrelated glyphs stay alpha29 byte-identical')
check(f[0xc6*16:0xc7*16]==oldf[0xc6*16:0xc7*16] and f[0xd6*16:0xd7*16]==oldf[0xd6*16:0xd7*16] and m[0xfb6:0xfb8]==oldm[0xfb6:0xfb8],'Shared or opaque C6/D6 and map tailFB6 remain intact')
check(not columns.intersection(inv.POOL),'Battle command glyphs are outside the inventory borrowed-cell pool')
d=meta['inventory_command_details'];variant=built[d['data_addresses'][0]:d['data_addresses'][0]+4096]
for c in sorted(columns):
 for tile in [c,c+16]:check(variant[tile*16:(tile+1)*16]==f[tile*16:(tile+1)*16],'Inventory variant retains battle glyph '+hex(tile))
for row in rows:
 raw,width=p.validate_asset(row,rom,font);check(width[0]<=len(next(s for s in u.FIELDS if s[0]==row['id'])[3])*8,row['id']+': full label width accepted')
 bad=dict(row,french='W'*20);reject(lambda:p.validate_asset(bad,rom,font),row['id']+': overflow rejected')
empty=copy.deepcopy(project)
for e in empty['assets']:
 if e['id'] in u.BATTLE_IDS:e['french']=''
check(p.build_project(rom,empty)[0]==base,'Clearing the three new fields reproduces released alpha29 byte-for-byte')
for row in rows:
 partial=copy.deepcopy(empty);next(e for e in partial['assets'] if e['id']==row['id'])['french']=row['french'];out,report=p.build_project(rom,partial);pf=decompress(out,u.FONT)[0];pm=decompress(out,u.MAP)[0]
 for other in rows:
  if other['id']==row['id']:continue
  spec=next(s for s in u.FIELDS if s[0]==other['id']);check(all(pf[t*16:(t+1)*16]==oldf[t*16:(t+1)*16] for c in spec[2] for t in [c,c+16]),row['id']+': other command pixels retained '+other['id'])
  check(all(pm[off+y*64:off+y*64+8]==oldm[off+y*64:off+y*64+8] for off in spec[4] for y in [0,1]),row['id']+': other command map retained '+other['id'])
minimal=copy.deepcopy(project)
for e in minimal['entries']+minimal['assets']:e['french']=''
next(e for e in minimal['assets'] if e['id']=='U021.message')['french']='EXAMINER';out,report=p.build_project(rom,minimal)
check(report['translated']==1 and out[0x15517:0x15534]==rom[0x15517:0x15534] and out[0x155d8:0x155f5]==rom[0x155d8:0x155f5],'EXAMINER alone leaves all settings/customization setup instructions untouched')
check(report['font_codes']==[],'Bitmap command never modifies the separate dialog font')
root=Path('work/emulation');runs=[]
for name,frames,page in [('alpha30_compiled_hold',53520,f),('alpha30_compiled_popup',53520,variant),('alpha30_compiled_return',53720,f),('alpha30_world_main',25220,None),('alpha30_world_custom',25420,None),('alpha30_world_potion',25220,None)]:
 directory=root/name;manifest=json.loads((directory/'run_manifest.json').read_text());check(manifest['rom_sha256']==hashlib.sha256(built).hexdigest() and manifest['exit_code']==0 and manifest['completed_frames']==str(frames),name+': exact native candidate completed')
 if page is not None:check((directory/'snesVideoRam.bin').read_bytes()[0xe000:0xf000]==page,name+': complete expected4KiB font page in native VRAM')
 trace=directory/'inventory_exit_dp.jsonl'
 if trace.exists():
  events=[json.loads(line) for line in trace.read_text().splitlines()];check(bool(events) and all(e['preserved'] for e in events),name+': existing helper registers/DP preserved')
 runs.append({'name':name,'manifest':manifest})
for new,old,frame in [('alpha30_world_main','alpha28_release_main',25200),('alpha30_world_custom','alpha28_current_world_custom',25400),('alpha30_world_custom','alpha28_current_world_custom',24800),('alpha30_world_potion','alpha27_current_world_potion',25200)]:
 check(ImageChops.difference(Image.open(root/new/f'frame{frame}.png'),Image.open(root/old/f'frame{frame}.png')).getbbox() is None,new+': other menu screenshot matches control at '+str(frame))
prior=json.loads(Path('work/projet_fr_before_battle_commands30.json').read_text(encoding='utf-8'));oldrows={e['id']:e['french'] for e in prior['entries']+prior['assets']};check(all(e['french']==oldrows[e['id']] for e in project['entries']+project['assets'] if e['id'] in oldrows),'Every previous French edit retained')
report={'candidate_sha256':hashlib.sha256(built).hexdigest(),'count':len(checks),'checks':checks,'native_runs':runs,'limits':['First encounter and selected world/menu contexts only','No exhaustive dynamic consumers or full-game playthrough verified','Action semantics/control comparisons were also tested on byte-identical decoded prototype resources; prototype ROM hash differs due padding/variant pages']}
Path('outputs/treasure_hunter_fr/verification_commandes_combat30.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('PASS',len(checks),'battle command integration checks')
