import json,hashlib
from pathlib import Path
root=Path('work/emulation');runs=[]
for name,item in [('alpha17_f818_probe','Fruit d’épée'),('alpha17_f818_wide','Fruit de casque')]:
 d=root/name;assert (d/'complete.txt').read_text()=='3600';m=json.loads((d/'run_manifest.json').read_text());runs.append({'run':name,'manifest':m,'frames':3600,'item':item,'observed':'Two complete lines, French dynamic item name and text return visible. Screenshot3100 inspected.','screenshot_sha256':hashlib.sha256((d/'frame03100.png').read_bytes()).hexdigest()})
Path('work/f818_native_verification_alpha17.json').write_text(json.dumps({'scope':'Diagnostic initial two-line frame redirected to D09E4C1; WRAM18DF seeded. Not actual item acquisition or full-game validation.','maximum_current_name':'Fruit de casque, inventory gameID60,96px;100px budget covers current names.','runs':runs},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
