from pathlib import Path
p=Path('work/prototype_inventory_switch26.py');s=p.read_text(encoding='utf-8').replace('0x83d5dd','0x82d5dd');p.write_text(s,encoding='utf-8')
