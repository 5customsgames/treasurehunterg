from pathlib import Path
f=Path('work/translate_dialogues24.py');s=f.read_text(encoding='utf-8').replace("<F8:0C02>, je t'aime ! <F8:16A7>","<F8:0C02> chérie ! <F8:16A7>");f.write_text(s,encoding='utf-8')
