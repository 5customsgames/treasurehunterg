from pathlib import Path
import json
p=Path('outputs/treasure_hunter_fr/thg_title.py');s=p.read_text(encoding='utf-8').replace('            cursor += 3','            cursor += 8');p.write_text(s,encoding='utf-8')
p=Path('outputs/treasure_hunter_fr/projet_fr.json');v=json.loads(p.read_text(encoding='utf-8'));next(e for e in v['assets'] if e['id']=='T001.message')['subject']='Écran titre : continuer la partie';p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=Path('work/check_project.py');s=p.read_text(encoding='utf-8').replace("('menu_graphics','place_labels')", "('menu_graphics','place_labels','title_graphics')").replace("'graphics_translated','places_translated')", "'graphics_translated','title_translated','places_translated')");p.write_text(s,encoding='utf-8')
p=Path('work/check_editor.py');s=p.read_text(encoding='utf-8').replace("('menus',40)","('menus',42)").replace("==40,'Menus", "==42,'Menus");s=s.replace("'thg_graphics.py','thg_places.py'", "'thg_graphics.py','thg_title.py','thg_places.py'")
anchor="app.tree.selection_set('M031.message');app.select();app.check()";assert anchor in s;s=s.replace(anchor,"""app.tree.selection_set('T000.message');app.select();app.check()
check(app.fr.get('1.0','end-1c')=='NOUVEAU JEU' and '88 px / 96' in app.validation.get(),'Full NOUVEAU JEU is editable within the extended96-pixel title')
app.tree.selection_set('T001.message');app.select();app.check()
check(app.fr.get('1.0','end-1c')=='CONTINUE','CONTINUE retains the user-requested wording')
"""+anchor);p.write_text(s,encoding='utf-8')
