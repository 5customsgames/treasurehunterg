from pathlib import Path
import json,hashlib
from PIL import Image,ImageChops
root=Path('work/emulation');d=json.loads(Path('work/battle_announcements_center28.json').read_text(encoding='utf-8'));checks=[]
def check(ok,label):
 assert ok,label
 checks.append(label)
rom=Path('work/diagnostics/alpha28_announcements_center.sfc').read_bytes();sha=hashlib.sha256(rom).hexdigest();check(sha==d['sha256'],'Center prototype ROM hash matches recorded construction')
for name,level,cols in [('alpha28_center_registers',1,[8,4]),('alpha28_center_level255',255,[7,4]),('alpha28_center_fallback',1,[3,0])]:
 p=root/name;m=json.loads((p/'run_manifest.json').read_text());expected=sha if 'fallback' not in name else hashlib.sha256(Path('work/diagnostics/alpha28_center_fallback.sfc').read_bytes()).hexdigest()
 check(m['rom_sha256']==expected and m['exit_code']==0 and m['completed_frames']=='53120',name+': exact native run completed')
 check(hashlib.sha256((p/'run.lua').read_bytes()).hexdigest()==m['script_sha256'],name+': executed Lua hash matches')
 rows=[json.loads(line) for line in (p/'announcement_center_registers.jsonl').read_text().splitlines()]
 check(len(rows)==2 and all(r['preserved'] for r in rows),name+': A/X/Y/P/DBR/SP and all direct page preserved after original routine')
 check([r['column'] for r in rows]==cols,name+': exact expected native columns')
 calls=[json.loads(line) for line in (p/'battle_announcements.jsonl').read_text().splitlines() if '"stage":"entry"' in line]
 check(len(calls)==2 and calls[0]['level']==level,name+': observed numeric variable value')
a=root/'alpha28_center_fallback';b=root/'alpha28_announcements_earlier'
for frame in [52300,52500,53100]:check(ImageChops.difference(Image.open(a/f'frame{frame}.png'),Image.open(b/f'frame{frame}.png')).getbbox() is None,'Unselected source fallback screenshot identical at '+str(frame))
for file in ['snesVideoRam.bin','snesSpriteRam.bin','snesCgRam.bin']:check((a/file).read_bytes()==(b/file).read_bytes(),'Fallback final '+file+' identical to original path')
canvas=Image.new('RGB',(768,240))
for i,name in enumerate(['alpha28_announcements_earlier','alpha28_center_registers','alpha28_center_level255']):canvas.paste(Image.open(root/name/'frame52500.png'),(256*i,0))
canvas.save('work/battle_announcements_center_contact28.png')
report={'prototype_sha256':sha,'count':len(checks),'checks':checks,'metadata':d,'manual_review':'English control / full French text and level1 / full French text and injected level255 inspected in contact sheet','limits':['Not integrated in editor/compiler yet; fixed diagnostic allocations','Level255 is a display-width fixture, not a naturally reached grid level','Fallback frame52900 has a transient sprite animation timing difference; 53100 and final VRAM/OAM/palette match','Earlier jump-only and pointer-only prototypes are invalidated; native centering counts 20 glyphs and underflows on the full French line','Natural announcement setup executes52247/52248 before previous52340 savestate']}
Path('work/battle_center_verification28.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('PASS',len(checks),'announcement prototype checks')
