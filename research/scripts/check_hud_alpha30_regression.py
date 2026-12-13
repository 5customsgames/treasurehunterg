"""Regression guard: the 10 HUD fields are the only change to the project.

Clears H000..H009.french in memory, rebuilds, and requires the result to be
byte-identical to the alpha30 delivery (work/reprise_alpha30.sfc). This proves
the HUD migration did not alter any existing French retouch.

Reads work/roms/en.sfc and work/reprise_alpha30.sfc; writes nothing.
"""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, 'outputs/treasure_hunter_fr')
from thg_codec import load_rom
from thg_project import build_project

ROOT = Path('.')
_, rom = load_rom(str(ROOT / 'work/roms/en.sfc'))
project = json.loads((ROOT / 'outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'))
for row in project['assets']:
    if row.get('family') == 'hud_status':
        row['french'] = ''
        row['status'] = 'todo'

result, report = build_project(rom, project)
base = (ROOT / 'work/reprise_alpha30.sfc').read_bytes()
match = bytes(result) == base
print('alpha30 target :', hashlib.sha256(base).hexdigest())
print('cleared rebuild:', hashlib.sha256(bytes(result)).hexdigest())
print('byte-identical :', match)
if not match:
    diff = [i for i in range(len(base)) if base[i] != result[i]]
    print('first differing offsets:', ['0x%06X' % i for i in diff[:10]])
    raise SystemExit(1)
