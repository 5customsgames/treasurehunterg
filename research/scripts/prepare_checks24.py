from pathlib import Path
p=Path('work/check_editor.py');s=p.read_text(encoding='utf-8').replace("('menus',59)","('menus',64)").replace("==59,'Menus have","==64,'Menus have");needle="app.tree.selection_set('G001.message');app.select();app.check()";s=s.replace(needle,"""app.tree.selection_set('U015.message');app.select();app.check()
check(app.fr.get('1.0','end-1c')=='VALIDER' and 'capitales françaises' in app.validation.get(),'Controller confirmation action is independently editable')
app.tree.selection_set('U019.message');app.select();app.check()
check(app.fr.get('1.0','end-1c')=='TERMINER' and 'capitales françaises' in app.validation.get(),'End-customization command is distinct from remember-position label')
"""+needle);p.write_text(s,encoding='utf-8')
for name in ['check_title.py','check_credits.py','check_graphics.py','check_saved_locations.py','check_interface.py','check_config.py']:
 p=Path('work')/name;s=p.read_text(encoding='utf-8').replace('alpha23_candidate','alpha24_candidate').replace('alpha23_credit_text','alpha24_credit_text').replace('alpha23_main_menu','alpha24_main_menu').replace('alpha23_inventory','alpha24_inventory').replace('alpha23_config_integrated','alpha24_config_integrated').replace('alpha23_custom_integrated','alpha24_custom_integrated').replace('alpha23_toggle_integrated','alpha24_toggle_integrated')
 if name=='check_interface.py':
  s=s.replace("in (0x24f,0x25f)","in (0x24f,0x25f,0x24b,0x25b,0x284,0x294,0x287,0x297,0x268,0x278,0x26c,0x27c,0x28a,0x29a,0x2e0,0x2f0)").replace('including DASH preserved','outside declared fields preserved')
 if name=='check_config.py':
  s=s.replace("'Remaining English controller commands are not yet translated.'", "'Controller commands now translated; further paths still require review.'")
 p.write_text(s,encoding='utf-8')
