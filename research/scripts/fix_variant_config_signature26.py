from pathlib import Path
p=Path('work/prototype_inventory_switch26.py');s=p.read_text(encoding='utf-8').replace("2,0xdf,'a9f58dd718',0x83d5dd", "2,0xdf,r[0x155d8:0x155dd].hex(),0x83d5dd");p.write_text(s,encoding='utf-8')
