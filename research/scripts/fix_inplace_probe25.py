from pathlib import Path
p=Path('work/inplace_font_probe25.py');s=p.read_text(encoding='utf-8').replace('end=0x12c2b','end=0x12c2c').replace('b[0x104ab]=0x20','b[0x104aa]=0x20');p.write_text(s,encoding='utf-8')
