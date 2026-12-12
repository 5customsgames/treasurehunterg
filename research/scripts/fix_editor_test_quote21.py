from pathlib import Path
p=Path('work/check_editor.py');s=p.read_text(encoding='utf-8').replace("'Menus' have a dedicated Messages filter'", "'Menus have a dedicated Messages filter'");p.write_text(s,encoding='utf-8')
