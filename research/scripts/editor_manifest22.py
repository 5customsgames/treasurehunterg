from pathlib import Path
p=Path('work/check_editor.py');s=p.read_text(encoding='utf-8').replace("'thg_title.py','thg_credits.py'","'thg_title.py','thg_interface.py','thg_credits.py'");p.write_text(s,encoding='utf-8')
