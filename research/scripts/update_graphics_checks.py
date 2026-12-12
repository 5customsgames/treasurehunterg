from pathlib import Path
p=Path('work/check_project.py');s=p.read_text(encoding='utf-8');s=s.replace("for row in project['assets']:\n bank=", "for row in project['assets']:\n if row.get('family')=='menu_graphics':continue\n bank=")
p.write_text(s,encoding='utf-8')
p=Path('work/check_editor.py');s=p.read_text(encoding='utf-8').replace("('menus',33)","('menus',36)").replace("len(app.tree.get_children())==33,'Menus", "len(app.tree.get_children())==36,'Menus")
anchor="app.tree.selection_set('M031.message');app.select();app.check()"
new="""app.tree.selection_set('G001.message');app.select();app.check()
check(app.fr.get('1.0','end-1c')=='Choisir case' and 'police graphique sans accents' in app.validation.get(),'Save tilemap title is independently editable with its own font validation')
app.set_text(app.fr,'Très bien');app.check()
check('accents indisponibles' in app.validation.get(),'Save tilemap rejects unsupported accents rather than writing dialog glyphs')
app.set_text(app.fr,'Choisir case');app.stash()
"""+anchor
assert anchor in s;s=s.replace(anchor,new)
s=s.replace("['thg_editor.py','thg_project.py','thg_codec.py','projet_fr.json']", "['thg_editor.py','thg_project.py','thg_codec.py','thg_graphics.py','thg_lz.py','projet_fr.json']")
p.write_text(s,encoding='utf-8')
