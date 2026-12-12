from pathlib import Path
f=Path('work/translate_dialogues27.py');s=f.read_text(encoding='utf-8').replace("<F8:1689> !? D'où vient-elle ?","<F8:1689> !? À vous ?");f.write_text(s,encoding='utf-8')
