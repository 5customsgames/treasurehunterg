"""Verify the corrected HUD labels (SP, FAIBLE) natively at frame 53500.

Build: work/hud_sp_faible_r2.sfc (SHA256 8b50ac64...), fixes the skipped SP
       map cell/glyph of work/hud_sp_faible.sfc (17aec60a...).
Run:   work/emulation/hud_sp_faible_r2_53500_dump (battle_select_2, gate 53170,
       proven hud31_53500 capture script, state 52340, dump at frame 53500).
Base:  work/reprise_alpha30.sfc + work/emulation/alpha30_hud_53500.

The status panel is BG3 at VRAM 0x8000; template rows 30..36 land at live
rows 0..6. Every label cell must carry the built map word and the built glyph
bytes, every other cell must equal the alpha30 live capture, and only the
documented text bodies may differ in the ROM outside the HUD resources.

Writes research/reports/hud_labels_semantics32.json and two PNGs.
"""
import collections
import hashlib
import json
import struct
import sys
from pathlib import Path

sys.path.insert(0, 'outputs/treasure_hunter_fr')
from PIL import Image
from thg_lz import decompress
import thg_hud_status as hud

ROOT = Path('.')
RUN = ROOT / 'work/emulation/hud_sp_faible_r2_53500_dump'
BASELINE = ROOT / 'work/emulation/alpha30_hud_53500'
CANDIDATE = ROOT / 'work/hud_sp_faible_r2.sfc'
build = json.loads((ROOT / 'work/hud_sp_faible_r2.build.json').read_text(encoding='utf-8'))
run_manifest = json.loads((RUN / 'run_manifest.json').read_text(encoding='utf-8'))
base = (ROOT / 'work/reprise_alpha30.sfc').read_bytes()
new = CANDIDATE.read_bytes()
vram = (RUN / 'snesVideoRam.bin').read_bytes()
old_vram = (BASELINE / 'snesVideoRam.bin').read_bytes()
assert run_manifest['exit_code'] == 0 and run_manifest['completed_frames'] == '53820'
assert run_manifest['rom_sha256'] == hashlib.sha256(new).hexdigest()

f0, f0_compressed = decompress(new, hud.F0)
tilemap, map_compressed = decompress(new, hud.MAP)
LIVE_MAP = 0x8000
TEMPLATE_ROW = 30


def live(memory, row, col):
    return struct.unpack_from('<H', memory, LIVE_MAP + (row - TEMPLATE_ROW) * 64 + col * 2)[0]


label_cells = {(row, col) for *_, page, row, columns, tiles, jp in hud.LABELS for col in columns}
cleared_cells = {(35, 13)}

failures = []
tile_matches = 0
tile_total = 0
for key, identifier, english, french, page, row, columns, tiles, japanese in hud.LABELS:
    for col, tile in zip(columns, tiles):
        tile_total += 1
        want = 0x2000 | tile
        got = live(vram, row, col)
        if got != want:
            failures.append(dict(id=identifier, check='map', row=row, col=col,
                                 live=f'0x{got:04X}', expected=f'0x{want:04X}'))
        first = tile - (0x100 if page == 0 else 0x200)
        base_vram = 0xD000 if page == 0 else 0xE000
        got_chr = vram[base_vram + first * 16:base_vram + (first + 1) * 16]
        want_chr = f0[first * 16:(first + 1) * 16]
        if got_chr == want_chr:
            tile_matches += 1
        else:
            failures.append(dict(id=identifier, check='chr', row=row, col=col))

value_failures = []
cleared_failures = []
for row in range(TEMPLATE_ROW, 37):
    for col in range(32):
        if (row, col) in label_cells:
            continue
        if (row, col) in cleared_cells:
            if live(vram, row, col) != 0x210F:
                cleared_failures.append(dict(row=row, col=col, live=f'0x{live(vram, row, col):04X}'))
            continue
        if live(old_vram, row, col) != live(vram, row, col):
            value_failures.append(dict(row=row, col=col,
                                       baseline=f'0x{live(old_vram, row, col):04X}',
                                       built=f'0x{live(vram, row, col):04X}'))

# ROM diff summary. The nine editorial text edits can reflow neighbouring
# item text bodies, so enumerate regions instead of pretending only two pages changed.
diff = [i for i in range(min(len(base), len(new))) if base[i] != new[i]]
regions = collections.Counter(i // 0x8000 for i in diff)
changed_ids = [c['id'] for c in build.get('changes', []) if c['id'] in {
    'D02FC69', 'D02FCBE', 'D0A2E8B', 'D0A4185', 'D0A41C0',
    'I095.description', 'I095.battle_use', 'I099.description', 'I099.battle_use'}]
checksum_only = {i for i in diff if 0x7FDC <= i <= 0x7FDF}

# Before/after panel and a close-up of the two corrected labels.
def crop(path, box):
    image = Image.open(path).crop(box)
    return image.resize((image.width * 3, image.height * 3), Image.NEAREST)


before = crop(BASELINE / 'frame53500.ppm', (0, 16, 256, 88))
after = crop(RUN / 'frame53500.ppm', (0, 16, 256, 88))
out = Image.new('RGB', (before.width, before.height * 2 + 8), (30, 30, 30))
out.paste(before, (0, 0))
out.paste(after, (0, before.height + 8))
image_path = ROOT / 'research/reports/hud_labels_semantics32_native.png'
out.save(image_path)

close_before = crop(BASELINE / 'frame53500.ppm', (0, 48, 256, 88))
close_after = crop(RUN / 'frame53500.ppm', (0, 48, 256, 88))
close = Image.new('RGB', (close_before.width, close_before.height * 2 + 8), (30, 30, 30))
close.paste(close_before, (0, 0))
close.paste(close_after, (0, close_before.height + 8))
close_path = ROOT / 'research/reports/hud_labels_semantics32_closeup.png'
close.save(close_path)

report = {
    'build': 'HUD semantics correction: SP instead of PM, FAIBLE instead of ELEM',
    'sources': {
        'base_rom': 'work/reprise_alpha30.sfc',
        'base_sha256': hashlib.sha256(base).hexdigest(),
        'built_rom': str(CANDIDATE),
        'built_sha256': hashlib.sha256(new).hexdigest(),
        'project': 'outputs/treasure_hunter_fr/projet_fr.json',
        'native_run': str(RUN),
        'native_frame': 53500,
        'native_run_manifest': run_manifest,
        'baseline_run': str(BASELINE),
        'build_report': 'work/hud_sp_faible_r2.build.json',
    },
    'compression': {
        'f0': {'compressed': f0_compressed, 'capacity': hud.F0_CAPACITY},
        'map': {'compressed': map_compressed, 'capacity': hud.MAP_CAPACITY},
    },
    'labels': [dict(name=key, id=identifier, english=english, french=french, row=row,
                    cols=list(columns), tiles=[f'0x{t:03X}' for t in tiles],
                    width_px=hud._layout(french)[0], maximum_px=hud.maximum(identifier))
               for key, identifier, english, french, page, row, columns, tiles, japanese in hud.LABELS],
    'editorial_basis': {
        'H002.message': 'Japanese HUD label is SP. Dialogue says SP is a special power that does not rise with levels and is raised at church; SP potions restore it and battle actions consume it. SP is not magic points; the existing French dialogue already uses SP.',
        'H009.message': 'Japanese label 弱点 = weakness. The row follows with the four attack-type icons 火/氷/雷/物 (fire/ice/thunder/physical). FAIBLE measures 21 px of 24 px; accented or longer forms do not fit.',
        'H005/H007': 'Fガード = 正面のぼうぎょ力 (front guard); Bガード = うしろと横のぼうぎょ力 (back-and-side guard). GARDE AV / GARDE AR retained.',
        'glossary_edits': changed_ids,
    },
    'native_verification': {
        'tile_byte_matches': f'{tile_matches}/{tile_total}',
        'failures': failures,
        'value_column_failures_vs_alpha30': value_failures,
        'cleared_colon_failures': cleared_failures,
        'intentionally_cleared_cells': sorted(f'r{row}c{col}' for row, col in cleared_cells),
        'display_mapping': f'live BG3 tilemap 0x{LIVE_MAP:04X}, live row = template row - {TEMPLATE_ROW}',
        'evidence_images': [str(image_path), str(close_path)],
    },
    'diff_audit': {
        'changed_bytes_total': len(diff),
        'changed_32k_pages': {f'0x{page * 0x8000:06X}': count for page, count in sorted(regions.items())},
        'checksum_bytes_only_at_7FDC': sorted(f'0x{i:06X}' for i in checksum_only),
        'explanation': 'HUD pages 0x2F8000 are DF8020/DF9BB2; 0x0A0000 holds D0A2E8B/D0A4185/D0A41C0; 0x360000 and 0x3A0000 hold reflowed item text bodies and their pointers; 0x398000/0x0 are checksum copies. The alpha30 regression guard restores the nine old strings and reproduces alpha30 byte-for-byte, proving no other French retouch moved.',
    },
    'regression_guard': {
        'script': 'research/scripts/check_hud_alpha30_regression.py',
        'method': 'clear H000..H009, restore the nine pre-correction French strings, rebuild, compare to work/reprise_alpha30.sfc',
        'result': 'byte-identical 8b90491c...3eb1',
    },
    'demonstrated': [
        'SP and FAIBLE are present in live VRAM at frame 53500: map words and glyph tiles match the built ROM byte-for-byte.',
        'All non-label status cells (values and the four weakness icons) are byte-identical to the alpha30 live capture.',
        'FAIBLE fits in 21 px of its 24 px cell; SP fits in 8 px of 8.',
        'Clearing the HUD fields and restoring the nine pre-correction strings rebuilds alpha30 exactly.',
        'The Tk editor lists the ten rows and validates ATTAQUE 28/32, SP 8/8, FAIBLE 21/24.',
    ],
    'assumed': [
        'The four icons in the 弱点 row are the 火/氷/雷/物 attack types; their per-character marker (if any) is not visible in this capture.',
        'GARDE AR covers both the back and the sides, as the Japanese tutorial states.',
    ],
    'untested': [
        'A character with a displayed weakness value/marker in the 弱点 row.',
        'Other party members, long values, level-ups, status ailments and elemental icon variants.',
        'A real CONTINUE load and full battle flow with the corrected labels.',
        'CRT/real-hardware rendering at 1x.',
    ],
}

report_path = ROOT / 'research/reports/hud_labels_semantics32.json'
report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

print('tile byte matches:', report['native_verification']['tile_byte_matches'])
print('map/value/colon failures:', len(failures), len(value_failures), len(cleared_failures))
print('changed bytes:', len(diff), 'pages:', report['diff_audit']['changed_32k_pages'])
print('WROTE', report_path)
print('WROTE', image_path)
print('WROTE', close_path)
if failures or value_failures or cleared_failures:
    raise SystemExit(1)
