from pathlib import Path
p=Path('work/check_editor.py');s=p.read_text(encoding='utf-8').replace("'88 px / 96'","'87 px / 96'");p.write_text(s,encoding='utf-8')
