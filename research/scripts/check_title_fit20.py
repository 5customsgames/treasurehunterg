import sys
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');import thg_title as t
rom=Path('work/roms/en.sfc').read_bytes();rows=[{'id':'T000.message','french':'NOUV. JEU'},{'id':'T001.message','french':'CHARGER'}]
print([t.validate_text(r['id'],r['french'],rom)[1] for r in rows]);print(t.build(rom,rows)[1])
