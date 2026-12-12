from pathlib import Path
f=Path('work/translate_dialogues29.py');s=f.read_text(encoding='utf-8').replace('Tu ne trouves pas ? Le sang de Papa coule décidément dans nos veines.','On a bien le sang de Papa, tu ne trouves pas ?');f.write_text(s,encoding='utf-8')
