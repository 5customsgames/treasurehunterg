import sys
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');import thg_credits as c
r=Path('work/roms/en.sfc').read_bytes()
for text in [c.SOURCE_TEXT,'Traduction Française','5CUSTOMS']:print(text,c.layout(r,text)[1])
