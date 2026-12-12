from pathlib import Path
import sys,json,shutil
r=Path('outputs/treasure_hunter_fr');f=r/'thg_project.py';s=f.read_text(encoding='utf-8');shutil.copyfile(f,'work/thg_project_before_loot_stream.py')
s=s.replace("confidence='table_structure',build_support='native_dictionary',active=True,french='',status='todo',","confidence='table_structure',build_support='far_stream' if '<F8:18>' in decoded['text'] else 'native_dictionary',active=True,french='',status='todo',")
s=s.replace("if row.get('build_support')=='choice_stream':continue","if row.get('build_support') in ('choice_stream','far_stream'):continue")
s=s.replace("[e for e in selected_assets if e.get('build_support')=='choice_stream']","[e for e in selected_assets if e.get('build_support') in ('choice_stream','far_stream')]")
s=s.replace("compiled_assets[row['id']] if row.get('build_support')=='choice_stream' else validate_translation","compiled_assets[row['id']] if row.get('build_support') in ('choice_stream','far_stream') else validate_translation")
f.write_text(s,encoding='utf-8');sys.path.insert(0,str(r.resolve()));import thg_project as p,thg_codec as c
f=r/'projet_fr.json';v=json.loads(f.read_text(encoding='utf-8'));shutil.copyfile(f,'work/projet_fr_before_loot_stream.json');refs={e['id']:e for e in p.combat_message_entries(c.load_rom('work/roms/en.sfc')[1])}
for e in v['assets']:
 if e['id'] in refs:e['build_support']=refs[e['id']]['build_support']
f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
