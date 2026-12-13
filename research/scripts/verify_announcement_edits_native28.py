from pathlib import Path
import hashlib,json
from PIL import Image,ImageChops
root=Path('work/emulation');checks=[];runs=[];full=root/'alpha28_announcements_compiled';baseline=root/'alpha28_announcements_earlier'
def check(ok,label):
 assert ok,label
 checks.append(label)
for name,rom,columns,selected_box,original_box in [('alpha28_partial_grid_native','work/alpha28_partial_N000.sfc',[8,0],(0,136,256,152),(0,168,256,184)),('alpha28_partial_order_native','work/alpha28_partial_N001.sfc',[3,4],(0,168,256,184),(0,136,256,152)),('alpha28_order_only_native','work/alpha28_announcement_only.sfc',[3,4],(0,168,256,184),(0,136,256,152))]:
 p=root/name;m=json.loads((p/'run_manifest.json').read_text());h=hashlib.sha256(Path(rom).read_bytes()).hexdigest()
 check(m['rom_sha256']==h and m['exit_code']==0 and m['completed_frames']=='53120',name+': exact native partial candidate completed')
 check(hashlib.sha256((p/'run.lua').read_bytes()).hexdigest()==m['script_sha256'],name+': executed Lua hash')
 traces=[json.loads(line) for line in (p/'announcement_center_registers.jsonl').read_text().splitlines()];check(len(traces)==2 and all(r['preserved'] for r in traces),name+': registers and full DP preserved')
 check([r['column'] for r in traces]==columns,name+': selected context centered and original context preserved')
 im=Image.open(p/'frame52500.png');old=Image.open(baseline/'frame52500.png');fr=Image.open(full/'frame52500.png')
 check(ImageChops.difference(im.crop(original_box),old.crop(original_box)).getbbox() is None,name+': unselected label pixels exactly match English control')
 check(ImageChops.difference(im.crop(selected_box),fr.crop(selected_box)).getbbox() is None,name+': selected label pixels exactly match full French candidate')
 runs.append({'name':name,'manifest':m,'expected_columns':columns})
p=root/'alpha28_announcement_max_native';m=json.loads((p/'run_manifest.json').read_text());h=hashlib.sha256(Path('work/alpha28_announcement_max.sfc').read_bytes()).hexdigest()
check(m['rom_sha256']==h and m['exit_code']==0 and m['completed_frames']=='53120','Maximum-width diagnostic completed with exact ROM')
traces=[json.loads(line) for line in (p/'announcement_center_registers.jsonl').read_text().splitlines()]
check(len(traces)==2 and all(r['preserved'] for r in traces) and [r['column'] for r in traces]==[8,1],'Maximum-width text preserves registers and uses native column1')
im=Image.open(p/'frame52500.png');crop=im.crop((0,168,256,184));check(crop.getbbox()==(16,2,240,11),'224-pixel announcement stays fully inside the viewport')
first=im.crop((16,170,24,179));check(all(ImageChops.difference(first,im.crop((16+i*8,170,24+i*8,179))).getbbox() is None for i in range(28)),'All28 eight-pixel W glyphs render fully without clipping')
runs.append({'name':'alpha28_announcement_max_native','manifest':m,'expected_columns':[8,1],'fixture':'28 W glyphs, exactly224 pixels'})
report={'candidate_sha256':hashlib.sha256(Path('work/treasure_hunter_fr_alpha28_candidate.sfc').read_bytes()).hexdigest(),'count':len(checks),'checks':checks,'native_runs':runs,'limits':['Only initial natural battle announcement context tested','Announcement-only ROM is a diagnostic with all other French fields empty','No full-game centered-context coverage']}
Path('outputs/treasure_hunter_fr/verification_retouches_annonces28.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('PASS',len(checks),'partial announcement native checks')
