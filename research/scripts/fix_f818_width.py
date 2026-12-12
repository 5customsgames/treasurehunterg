from pathlib import Path
f=Path('outputs/treasure_hunter_fr/thg_project.py');s=f.read_text(encoding='utf-8');assert '0x16:100}.get' in s;s=s.replace('16 an item/ability. Never count variables as zero.','16/18 an item/ability (18 reads ID at WRAM 18DF then joins\n            # the same native lookup at 84:E6E0). Never count names as zero.').replace('0x16:100}.get','0x16:100,0x18:100}.get');f.write_text(s,encoding='utf-8')
import sys,json,shutil
sys.path.insert(0,str(f.parent.resolve()));import thg_project as p,thg_codec as c
f=f.parent/'projet_fr.json';v=json.loads(f.read_text(encoding='utf-8'));shutil.copyfile(f,'work/projet_fr_before_f818_width.json');rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom)
for e in v['entries']:
 if '<F8:18>' in e.get('french',''):
  old=e['french'];e['french']=p.wrap_dialogue(old,rom,font);p.validate_translation(e,rom,font)
  if old!=e['french']:e['note']+=' Mise en lignes corrigée : nom variable F8:18 compte désormais100px.';print(e['id'],repr(e['french']))
f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=Path('work/check_project.py');s=f.read_text(encoding='utf-8');needle="rejection('Restored aliases reject another actor index'";pos=s.index(needle);s=s[:pos]+"rejection('Variable item names count toward dialog width',dialog_mutation('D09E4C1','<F8:18>'+'M'*20))\n"+s[pos:];f.write_text(s,encoding='utf-8')
