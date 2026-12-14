"""Regression guard: current project vs the alpha30 delivery.

The project now differs from alpha30 in two intentional, documented ways:

1. the ten HUD fields (H000..H009) added after alpha30;
2. nine editorial corrections backed by the Japanese script (GARDE AV/AR in
   the tutorial, two seeds, and the status-screen explanation).

Clearing the HUD fields, disabling the alpha32 bottom-bar PV flag and
restoring the nine pre-correction French strings must rebuild alpha30
byte-for-byte. Any other difference is a regression.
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
project['bottom_bar_pv'] = False  # alpha32 feature; alpha30 predates the bottom-bar repaint

# French strings as delivered in alpha30, before the Japanese-backed corrections.
PREVIOUS_FRENCH = {
    'D02FC69': 'FGUARD protège de face. BGUARD\nprotège de dos et de côté.',
    'D02FCBE': 'Si sa BGUARD est faible, attaque\nton ennemi par-derrière !',
    'D0A2E8B': "L'ATQ mesure la force des coups.\nLa DEF av. protège de face,\net la DEF ar. protège...",
    'D0A4185': 'X ouvre les statistiques. Gauche\net droite changent de personnage. L\net R le font tourner.',
    'D0A41C0': "C'est bien ça ?",
    'I095.description': 'DEF av. +1',
    'I095.battle_use': 'DEF av. +1 / Ennemi : ATQ 56',
    'I099.description': 'DEF ar. +1',
    'I099.battle_use': 'DEF ar. +1 / Ennemi : ATQ 51',
}

rows = {row['id']: row for row in project['entries'] + project['assets']}
for identifier, french in PREVIOUS_FRENCH.items():
    rows[identifier]['french'] = french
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
print('restored non-HUD fields:', len(PREVIOUS_FRENCH))
if not match:
    diff = [i for i in range(len(base)) if base[i] != result[i]]
    print('first differing offsets:', ['0x%06X' % i for i in diff[:10]])
    raise SystemExit(1)
