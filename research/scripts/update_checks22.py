from pathlib import Path
p=Path('work/check_project.py');s=p.read_text(encoding='utf-8').replace("('menu_graphics','place_labels','title_graphics')","('menu_graphics','place_labels','title_graphics','interface_graphics')");p.write_text(s,encoding='utf-8')
p=Path('work/check_editor.py');s=p.read_text(encoding='utf-8').replace("==44,'Menus have", "==48,'Menus have");p.write_text(s,encoding='utf-8')
