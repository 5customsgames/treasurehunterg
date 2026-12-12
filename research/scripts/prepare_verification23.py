from pathlib import Path
import json
p=Path('work/config_audit23.json');d=json.loads(p.read_text(encoding='utf-8'));d.pop('english_error',None);d['reading_correction']={'SAVE':'Previously misread as SHOW in thin bitmap font; original English text is SAVE. Japanese きおく confirms remember-position meaning.','DASH':'Previously misread as CASH; customization screen confirms DASH action.'};p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for name in ['check_title.py','check_credits.py','check_graphics.py','check_saved_locations.py','check_interface.py']:
 p=Path('work')/name;s=p.read_text(encoding='utf-8').replace('alpha22_candidate','alpha23_candidate').replace('alpha22_credit_text','alpha23_credit_text').replace('alpha22_main_menu','alpha23_main_menu').replace('alpha22_inventory','alpha23_inventory');
 if name=='check_interface.py':
  s=s.replace("check(all(x==y or i in allowed_map", "allowed_map.update(i+j for i in range(0,len(m)-1,2) if struct.unpack_from('<H',m,i)[0]&1023 in (0x24f,0x25f) for j in (0,1))\ncheck(all(x==y or i in allowed_map")
  s=s.replace('including CASH','including DASH')
 p.write_text(s,encoding='utf-8')
