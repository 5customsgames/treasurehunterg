from pathlib import Path
p=Path('outputs/treasure_hunter_fr/thg_interface.py');s=p.read_text(encoding='utf-8').replace('CUSTOM_END=0x1D475','CUSTOM_END=0x1D476');p.write_text(s,encoding='utf-8')
p=Path('outputs/treasure_hunter_fr/thg_project.py');s=p.read_text(encoding='utf-8').replace('(thg_interface.CONFIG_SOURCE,0x1D475)','(thg_interface.CONFIG_SOURCE,thg_interface.CUSTOM_END)');p.write_text(s,encoding='utf-8')
