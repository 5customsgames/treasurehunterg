from pathlib import Path
p=Path('work/check_editor.py');s=p.read_text(encoding='utf-8').replace("('menus',44)","('menus',48)");needle="app.tree.selection_set('G001.message');app.select();app.check()";s=s.replace(needle,"""app.tree.selection_set('U002.message');app.select();app.check()
check(app.fr.get('1.0','end-1c')=='RÉGLER' and 'capitales françaises' in app.validation.get(),'Main-menu bitmap label is editable with its French capital font validation')
app.set_text(app.fr,'W'*20);app.check()
check('maximum' in app.validation.get(),'Oversized main-menu labels are rejected in editor')
app.set_text(app.fr,'RÉGLER');app.stash()
"""+needle);p.write_text(s,encoding='utf-8')
for name in ['check_title.py','check_credits.py','check_graphics.py','check_saved_locations.py']:
 p=Path('work')/name;s=p.read_text(encoding='utf-8').replace('alpha21_candidate','alpha22_candidate').replace('alpha21_credit_text','alpha22_credit_text');p.write_text(s,encoding='utf-8')
