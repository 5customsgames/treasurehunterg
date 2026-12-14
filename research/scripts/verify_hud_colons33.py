"""Verify the HUD-colon candidate (ATTAQUE:, GARDE AV:, GARDE AR:) natively.

Build: work/hud_colons33_candidate.sfc (SHA256 3c09c0ec...), produced from the
current project by the normal pipeline. It adds a two-pixel colon in the last
tile of the three left-column labels; the map words, the value columns and the
other HUD labels are unchanged relative to alpha32.

Run: work/emulation/hud_colons33_53500_dump (same proven hud31_53500 capture
script and save state as the alpha31/alpha32 HUD proofs, frame 53500).
Baseline: work/emulation/hud_sp_faible_r2_53500_dump (alpha31 labels, same
values at frame 53500) and work/treasure_hunter_fr_alpha32.sfc.

Writes research/reports/hud_colons33.json and two PNGs. This is a new candidate;
it does not repack, replace or certify the frozen alpha32 ZIP/IPS/manifest.
"""
import copy
import hashlib
import json
import struct
import sys
from pathlib import Path

sys.path.insert(0, 'outputs/treasure_hunter_fr')
from PIL import Image
from thg_codec import load_rom
from thg_lz import decompress
from thg_project import build_project
import thg_hud_status as hud

ROOT = Path('.')
RUN = ROOT / 'work/emulation/hud_colons33_53500_dump'
BASELINE = ROOT / 'work/emulation/hud_sp_faible_r2_53500_dump'
CANDIDATE = ROOT / 'work/hud_colons33_candidate.sfc'
ALPHA32 = ROOT / 'work/treasure_hunter_fr_alpha32.sfc'
PROJECT = ROOT / 'outputs/treasure_hunter_fr/projet_fr.json'
LIVE_MAP = 0x8000
TEMPLATE_ROW = 30
COLON_KEYS = ('ATTACK', 'FGUARD', 'BGUARD')

run_manifest = json.loads((RUN / 'run_manifest.json').read_text(encoding='utf-8'))
build = json.loads((ROOT / 'work/hud_colons33.build.json').read_text(encoding='utf-8'))
project = json.loads(PROJECT.read_text(encoding='utf-8'))
new = CANDIDATE.read_bytes()
alpha32 = ALPHA32.read_bytes()
vram = (RUN / 'snesVideoRam.bin').read_bytes()
old_vram = (BASELINE / 'snesVideoRam.bin').read_bytes()

assert run_manifest['exit_code'] == 0 and run_manifest['completed_frames'] == '53820'
assert run_manifest['rom_sha256'] == hashlib.sha256(new).hexdigest()
assert build['sha256'] == hashlib.sha256(new).hexdigest()

f0, f0_compressed = decompress(new, hud.F0)
f1, _ = decompress(new, hud.F1)
tilemap, map_compressed = decompress(new, hud.MAP)
alpha32_f0, _ = decompress(alpha32, hud.F0)
alpha32_f1, _ = decompress(alpha32, hud.F1)
alpha32_map, _ = decompress(alpha32, hud.MAP)
assert f1 == alpha32_f1, 'page 1 font changed'
assert tilemap == alpha32_map, 'status tilemap changed'

project_french = {row['id']: row.get('french', '') for row in project['assets']
                  if row.get('family') == 'hud_status'}
want = {'H003.message': 'ATTAQUE:', 'H005.message': 'GARDE AV:', 'H007.message': 'GARDE AR:'}
for identifier, text in want.items():
    assert project_french.get(identifier) == text, (identifier, project_french.get(identifier))


def live(memory, row, col):
    return struct.unpack_from('<H', memory, LIVE_MAP + (row - TEMPLATE_ROW) * 64 + col * 2)[0]


def glyph(memory, tile):
    base = 0xD000 if tile < 0x200 else 0xE000
    first = tile - (0x100 if tile < 0x200 else 0x200)
    return memory[base + first * 16:base + (first + 1) * 16]


def font_tile(font, tile):
    first = tile - (0x100 if tile < 0x200 else 0x200)
    return font[first * 16:(first + 1) * 16]


def pixels(data):
    return [[((data[y * 2] >> (7 - x)) & 1) | (((data[y * 2 + 1] >> (7 - x)) & 1) << 1)
             for x in range(8)] for y in range(8)]


label_cells = {(row, col) for *_, page, row, columns, tiles, jp in hud.LABELS for col in columns}
failures = []
tile_matches = 0
tile_total = 0
for key, identifier, english, french, page, row, columns, tiles, japanese in hud.LABELS:
    for col, tile in zip(columns, tiles):
        tile_total += 1
        got = live(vram, row, col)
        expected = 0x2000 | tile
        if got != expected:
            failures.append(dict(id=identifier, check='map', row=row, col=col,
                                 live=f'0x{got:04X}', expected=f'0x{expected:04X}'))
        if glyph(vram, tile) == font_tile(f0 if tile < 0x200 else f1, tile):
            tile_matches += 1
        else:
            failures.append(dict(id=identifier, check='chr', row=row, col=col, tile=f'0x{tile:03X}'))

value_failures = []
for row in range(TEMPLATE_ROW, 37):
    for col in range(32):
        if (row, col) in label_cells:
            continue
        if live(old_vram, row, col) != live(vram, row, col):
            value_failures.append(dict(row=row, col=col,
                                       baseline=f'0x{live(old_vram, row, col):04X}',
                                       built=f'0x{live(vram, row, col):04X}'))
            continue
        tile = live(vram, row, col) & 0x3FF
        if glyph(old_vram, tile) != glyph(vram, tile):
            value_failures.append(dict(row=row, col=col, tile=f'0x{tile:03X}', check='chr'))

colon_checks = []
for key, identifier, english, french, page, row, columns, tiles, japanese in hud.LABELS:
    if key not in COLON_KEYS:
        continue
    tile = tiles[-1]
    data = font_tile(f0, tile)
    assert glyph(vram, tile) == data
    art = pixels(data)
    bright = all(art[y][x] == 3 for y in (1, 2, 4, 5) for x in (6, 7))
    shadow = all(art[y][x] == 2 for y in (3, 6) for x in (6, 7))
    colon_checks.append(dict(id=identifier, tile=f'0x{tile:03X}',
                             bright_dots=bright, bottom_shadow=shadow,
                             pixels=';'.join(''.join(str(c) for c in row) for row in art)))
    if not bright or not shadow:
        failures.append(dict(id=identifier, check='colon', tile=f'0x{tile:03X}'))

alpha32_diff = [i for i in range(min(len(alpha32), len(new))) if alpha32[i] != new[i]]
checksum_only = {i for i in alpha32_diff if 0x7FDC <= i <= 0x7FDF}
outside = [i for i in alpha32_diff if i not in checksum_only]
f0_region = all(hud.F0 <= i < hud.F0 + hud.F0_CAPACITY for i in outside)
f0_tiles = sorted({i // 16 + 0x100 for i in range(4096) if f0[i] != alpha32_f0[i]})
assert f0_region, [hex(i) for i in outside if not (hud.F0 <= i < hud.F0 + hud.F0_CAPACITY)]
assert f0_tiles == [0x14A, 0x16A, 0x16B, 0x17E, 0x17F], [hex(t) for t in f0_tiles]
pages = sorted({i // 0x8000 for i in outside})
assert pages == [95], [hex(p * 0x8000) for p in pages]

# Behavioural guard: put the three French labels back without their colons and
# rebuild with the current code. This must reproduce alpha32 byte-for-byte.
_, source_rom = load_rom('work/roms/en.sfc')
reverted = copy.deepcopy(project)
without = {'H003.message': 'ATTAQUE', 'H005.message': 'GARDE AV', 'H007.message': 'GARDE AR'}
changed = 0
for row in reverted['assets']:
    if row.get('family') == 'hud_status' and row['id'] in without:
        row['french'] = without[row['id']]
        changed += 1
assert changed == 3
reverted_rom, _ = build_project(source_rom, reverted)
assert reverted_rom == alpha32, 'Reverting the colons no longer reproduces alpha32'


def crop(path, box):
    image = Image.open(path).crop(box)
    return image.resize((image.width * 3, image.height * 3), Image.NEAREST)


before = crop(BASELINE / 'frame53500.ppm', (0, 16, 256, 88))
after = crop(RUN / 'frame53500.ppm', (0, 16, 256, 88))
out = Image.new('RGB', (before.width, before.height * 2 + 8), (30, 30, 30))
out.paste(before, (0, 0))
out.paste(after, (0, before.height + 8))
image_path = ROOT / 'research/reports/hud_colons33_native.png'
out.save(image_path)

close_before = crop(BASELINE / 'frame53500.ppm', (0, 48, 256, 88))
close_after = crop(RUN / 'frame53500.ppm', (0, 48, 256, 88))
close = Image.new('RGB', (close_before.width, close_before.height * 2 + 8), (30, 30, 30))
close.paste(close_before, (0, 0))
close.paste(close_after, (0, close_before.height + 8))
close_path = ROOT / 'research/reports/hud_colons33_closeup.png'
close.save(close_path)

report = {
    'build': 'HUD colons candidate: ATTAQUE:, GARDE AV:, GARDE AR:',
    'status': 'new candidate; alpha32 ZIP/IPS/manifest remain frozen and unchanged',
    'sources': {
        'base_rom': 'work/roms/en.sfc',
        'base_sha256': project['source_sha256'],
        'alpha32_rom': 'work/treasure_hunter_fr_alpha32.sfc',
        'alpha32_sha256': hashlib.sha256(alpha32).hexdigest(),
        'candidate_rom': str(CANDIDATE),
        'candidate_sha256': hashlib.sha256(new).hexdigest(),
        'project': str(PROJECT),
        'native_run': str(RUN),
        'native_frame': 53500,
        'native_run_manifest': run_manifest,
        'baseline_run': str(BASELINE),
        'build_report': 'work/hud_colons33.build.json',
    },
    'compression': {
        'f0': {'compressed': f0_compressed, 'capacity': hud.F0_CAPACITY},
        'map': {'compressed': map_compressed, 'capacity': hud.MAP_CAPACITY},
    },
    'labels': [dict(name=key, id=identifier, english=english, french=french, row=row,
                    cols=list(columns), tiles=[f'0x{t:03X}' for t in tiles],
                    width_px=hud._layout(french, hud.maximum(identifier))[0],
                    maximum_px=hud.maximum(identifier))
               for key, identifier, english, french, page, row, columns, tiles, japanese in hud.LABELS],
    'native_verification': {
        'tile_byte_matches': f'{tile_matches}/{tile_total}',
        'failures': failures,
        'value_column_failures_vs_alpha31_baseline': value_failures,
        'colon_pixel_checks': colon_checks,
        'display_mapping': f'live BG3 tilemap 0x{LIVE_MAP:04X}, live row = template row - {TEMPLATE_ROW}',
        'evidence_images': [str(image_path), str(close_path)],
    },
    'diff_audit': {
        'changed_bytes_vs_alpha32': len(alpha32_diff),
        'checksum_bytes_only_at_7FDC': sorted(f'0x{i:06X}' for i in checksum_only),
        'changed_bytes_outside_checksum': len(outside),
        'changed_32k_pages_outside_checksum': {
            f'0x{page * 0x8000:06X}': sum(1 for i in outside if i // 0x8000 == page)
            for page in pages
        },
        'f0_changed_tiles': [f'0x{t:03X}' for t in f0_tiles],
        'f1_identical': f1 == alpha32_f1,
        'tilemap_identical': tilemap == alpha32_map,
        'explanation': 'Only the compressed page-0 font stream and the checksum differ from alpha32. The colon is painted inside the existing last label tiles; the map, page 1 and the value columns are untouched.',
    },
    'editorial_basis': {
        'english_panel': 'The English status panel prints ATTACK:, FGUARD: and BGUARD: with a colon; the French labels were longer and had filled the four-cell field, so the colon had been dropped.',
        'placement': 'A two-pixel colon with a bottom shadow is painted at the last two pixels of the fourth label tile. GARDE AV:/GARDE AR: use a two-pixel word gap instead of three so the text and colon fit in 32 px.',
        'not_changed': 'NIV, PV, SP, VITESSE, CRITIQUE, ESQUIVE and FAIBLE keep their current French labels without a colon; only the three requested left-column labels changed.',
    },
    'regression_guard': {
        'method': 'Restore ATTAQUE, GARDE AV and GARDE AR without their colons and rebuild with the current code, then compare to the frozen alpha32 ROM.',
        'result': 'byte-identical d1178b68...; the refactored layout/painter changes no other label or byte.',
    },
    'demonstrated': [
        'The candidate reaches frame 53500 with exit 0 and the expected ROM hash.',
        'The live panel shows ATTAQUE:, GARDE AV: and GARDE AR:; the colon dots are present at x=30..31 in the last tile of each label.',
        'All 31 HUD label map cells and glyph tiles match the built ROM byte-for-byte.',
        'All non-label cells of status rows 34..36 (values and weakness icons) are byte-identical to the alpha31 baseline capture.',
        'Page 1, the status tilemap and every ROM byte outside the page-0 font stream and the checksum are identical to alpha32.',
        'Restoring the three French labels without colons and rebuilding reproduces alpha32 byte-for-byte.',
    ],
    'assumed': [
        'The two-pixel colon is legible on a CRT and at 1x; the close-up is an emulator capture at 3x.',
        'The one-pixel gap between the last letter and the colon on GARDE AV:/GARDE AR: is acceptable; the letter-to-value spacing is tighter than in English.',
        'The colon after ATTAQUE: is right-aligned with the other two colons rather than placed immediately after the E.',
    ],
    'untested': [
        'Other party members, three-digit values and status ailments on the same rows.',
        'The Tk editor display and a full playthrough with the candidate ROM.',
        'CRT/real-hardware rendering at 1x.',
        'Packaging: no alpha33 ZIP/IPS/manifest has been produced or certified.',
    ],
}
report_path = ROOT / 'research/reports/hud_colons33.json'
report_path.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding='utf-8')
print('tile byte matches:', report['native_verification']['tile_byte_matches'])
print('map/glyph failures:', len(failures), 'value failures:', len(value_failures))
print('candidate sha256:', report['sources']['candidate_sha256'])
print('alpha32 diff bytes:', len(alpha32_diff), 'outside checksum:', len(outside))
print('WROTE', report_path)
print('WROTE', image_path)
print('WROTE', close_path)
if failures or value_failures:
    raise SystemExit(1)
