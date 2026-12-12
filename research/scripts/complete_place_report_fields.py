from pathlib import Path
p=Path('outputs/treasure_hunter_fr/thg_project.py');s=p.read_text(encoding='utf-8');s=s.replace('ability_translated=0,menu_translated=0,allocations', 'ability_translated=0,menu_translated=0,graphics_translated=0,places_translated=0,allocations').replace('compétences / menus incomplet','compétences / menus / lieux incomplet');p.write_text(s,encoding='utf-8')
