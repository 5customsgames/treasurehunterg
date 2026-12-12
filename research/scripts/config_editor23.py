from pathlib import Path
p=Path('outputs/treasure_hunter_fr/thg_editor.py');s=p.read_text(encoding='utf-8');needle='                self.validation.set(f"Menu : {widths[0]} px · capitales françaises. La construction vérifie la place après compression.");return';replacement='''                detail=" Les 24 premiers pixels sont aussi affichés dans les lignes de personnalisation : TOUCHES y donne TOUCHE." if row['id']=='U009.message' else ""
                self.validation.set(f"Menu : {widths[0]} px · capitales françaises. La construction vérifie la place après compression."+detail);return''';assert needle in s;s=s.replace(needle,replacement);p.write_text(s,encoding='utf-8')
p=Path('work/check_editor.py');s=p.read_text(encoding='utf-8').replace("('menus',48)","('menus',59)").replace("==48,'Menus have","==59,'Menus have");needle="app.tree.selection_set('G001.message');app.select();app.check()";s=s.replace(needle,"""app.tree.selection_set('U009.message');app.select();app.check()
check(app.fr.get('1.0','end-1c')=='TOUCHES' and '24 premiers pixels' in app.validation.get(),'Shared singular controller prefix is disclosed beside the editable plural label')
app.tree.selection_set('U008.message');app.select();app.check()
check(app.fr.get('1.0','end-1c')=='MÉMOIRE' and 'capitales françaises' in app.validation.get(),'Remember-position label is independently editable in Menus')
"""+needle);p.write_text(s,encoding='utf-8')
