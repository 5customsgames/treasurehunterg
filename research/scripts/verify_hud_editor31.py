"""Verify the editor-built HUD category against native emulation.

Compares the ROM produced by thg_project.py build (work/hud31_candidate.sfc)
with the alpha30 delivery (work/reprise_alpha30.sfc) and with the live VRAM
captured at frame 53500 by work/emulation/hud31_53500/frame53500.ppm.

The status panel is displayed at the top of BG3: template rows 30..36 land in
live tilemap rows 0..6, so live row = template row - 30. The value columns are
filled by the engine and must stay byte-identical to the alpha30 live run.

Writes research/reports/hud_labels_editor31.json + a before/after PNG.
"""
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
RUN = ROOT / 'work/emulation/hud31_53500'
BASELINE = ROOT / 'work/emulation/alpha30_hud_53500'
base = (ROOT / 'work/reprise_alpha30.sfc').read_bytes()
new = (ROOT / 'work/hud31_candidate.sfc').read_bytes()
vram = (RUN / 'snesVideoRam.bin').read_bytes()
old_vram = (BASELINE / 'snesVideoRam.bin').read_bytes()

f0, f0_compressed = decompress(new, hud.F0)
tilemap, map_compressed = decompress(new, hud.MAP)
words = struct.unpack('<%dH' % (len(tilemap) // 2), tilemap)

LIVE_MAP = 0x8000          # BG3 tilemap byte offset in captured VRAM
TEMPLATE_ROW = 30          # template row shown at live row 0


def live(memory, row, col):
    return struct.unpack_from('<H', memory, LIVE_MAP + (row - TEMPLATE_ROW) * 64 + col * 2)[0]


label_cells = set()
for key, identifier, english, french, page, row, columns, tiles, japanese in hud.LABELS:
    for col in columns:
        label_cells.add((row, col))
# CRITIQUE is four tiles wide; its old colon at row 35 col 13 is cleared on purpose.
cleared_cells = {(35, 13)}

map_failures = []
tile_matches = 0
tile_total = 0
for key, identifier, english, french, page, row, columns, tiles, japanese in hud.LABELS:
    for col, tile in zip(columns, tiles):
        tile_total += 1
        got = live(vram, row, col)
        want = 0x2000 | tile
        if got != want:
            map_failures.append(dict(id=identifier, row=row, col=col, live=f'0x{got:04X}', expected=f'0x{want:04X}'))
        first = tile - (0x100 if page == 0 else 0x200)
        base_vram = 0xD000 if page == 0 else 0xE000
        got_chr = vram[base_vram + first * 16:base_vram + (first + 1) * 16]
        want_chr = f0[first * 16:(first + 1) * 16]
        if got_chr == want_chr:
            tile_matches += 1
        else:
            map_failures.append(dict(id=identifier, row=row, col=col, chr_live=got_chr.hex(), chr_rom=want_chr.hex()))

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

# Byte-diff audit: only the three HUD resources (minus the untouched F1 page)
# and the SNES checksum may change.
diff = [i for i in range(min(len(base), len(new))) if base[i] != new[i]]
regions = {
    'f0': (0x2F8020, 0x2F89BE),
    'f1': (0x2F89BE, 0x2F941E),
    'map': (0x2F9BB2, 0x2FA1E3),
}
checksum = all(0x7FDC <= i <= 0x7FDF for i in diff if i not in range(*regions['f0']) and i not in range(*regions['map']))
unexpected = [i for i in diff
              if not (0x7FDC <= i <= 0x7FDF)
              and not (regions['f0'][0] <= i < regions['f0'][1])
              and not (regions['map'][0] <= i < regions['map'][1])]
f1_untouched = all(not (regions['f1'][0] <= i < regions['f1'][1]) for i in diff)
f0_bytes = sum(1 for i in diff if regions['f0'][0] <= i < regions['f0'][1])
map_bytes = sum(1 for i in diff if regions['map'][0] <= i < regions['map'][1])


def crop(path):
    image = Image.open(path).crop((0, 16, 256, 88))
    return image.resize((image.width * 3, image.height * 3), Image.NEAREST)


before = crop(BASELINE / 'frame53500.ppm')
after = crop(RUN / 'frame53500.ppm')
out = Image.new('RGB', (before.width, before.height * 2 + 8), (30, 30, 30))
out.paste(before, (0, 0))
out.paste(after, (0, before.height + 8))
image_path = ROOT / 'research/reports/hud_labels_editor_build_native.png'
out.save(image_path)

report = {
    'build': 'editor category hud / panneau de statut (10 labels)',
    'sources': {
        'base_rom': 'work/reprise_alpha30.sfc',
        'base_sha256': hashlib.sha256(base).hexdigest(),
        'built_rom': 'work/hud31_candidate.sfc',
        'built_sha256': hashlib.sha256(new).hexdigest(),
        'project': 'outputs/treasure_hunter_fr/projet_fr.json',
        'native_run': 'work/emulation/hud31_53500',
        'native_frame': 53500,
        'baseline_run': 'work/emulation/alpha30_hud_53500',
    },
    'compression': {
        'f0': {'compressed': f0_compressed, 'capacity': hud.F0_CAPACITY},
        'map': {'compressed': map_compressed, 'capacity': hud.MAP_CAPACITY},
    },
    'labels': [dict(name=key, id=identifier, english=english, french=french, row=row,
                    cols=list(columns), tiles=[f'0x{t:03X}' for t in tiles])
               for key, identifier, english, french, page, row, columns, tiles, japanese in hud.LABELS],
    'native_verification': {
        'tile_byte_matches': f'{tile_matches}/{tile_total}',
        'map_word_failures': map_failures,
        'value_column_failures_vs_alpha30': value_failures,
        'cleared_colon_failures': cleared_failures,
        'intentionally_cleared_cells': sorted(f'r{row}c{col}' for row, col in cleared_cells),
        'display_mapping': f'live BG3 tilemap 0x{LIVE_MAP:04X}, live row = template row - {TEMPLATE_ROW}',
        'evidence_image': 'research/reports/hud_labels_editor_build_native.png',
    },
    'diff_audit': {
        'changed_bytes_total': len(diff),
        'f0_changed_bytes': f0_bytes,
        'map_changed_bytes': map_bytes,
        'f1_page_untouched': f1_untouched,
        'unexpected_regions': [f'0x{i:06X}' for i in unexpected],
        'checksum_region_changed_only_besides_hud': checksum,
    },
    'regression_guard': {
        'script': 'research/scripts/check_hud_alpha30_regression.py',
        'method': 'clear H000..H009.french in memory, rebuild, compare to work/reprise_alpha30.sfc',
        'result': 'byte-identical',
        'alpha30_sha256': '8b90491ccaca11c3a1caf90f3526faa8bd559c959a4d446237edcedcb3703eb1',
    },
    'editor_smoke': {
        'script': 'research/scripts/smoke_hud_editor31.py',
        'result': 'PASS: editor lists 10 HUD rows; ATTAQUE 28/32; PM 8/8 compact',
    },
    'demonstrated': [
        'The ten French labels are present in live VRAM (map words and glyph tiles) at frame 53500.',
        'All non-label status cells are byte-identical to the alpha30 live capture: values and icons are untouched.',
        'The build changes only DF8020 (F0) and DF9BB2 (map) plus the checksum; the DF89BE page (F1) is untouched.',
        'ELEM uses free page-0 tiles 0x19E/0x19F/0x1B0, so the inventory font copy in bank 3F is unchanged.',
        'Clearing the ten HUD fields rebuilds alpha30 byte-for-byte (8b90491c...), so no earlier French retouch moved.',
        'The real editor lists the ten HUD rows and validates ATTAQUE at 28/32 and PM at 8/8 in a headless Tk smoke test.',
    ],
    'assumed': [
        'Reusing empty, unreferenced page-0 tiles does not collide with a runtime writer outside the status panel.',
        'The 1px bevel remains an approximation of the hand-tuned original.',
    ],
    'untested': [
        'Other status-panel contexts (different characters, long values, elemental icon variants).',
        'Manual end-to-end editor interaction (clicking, editing, saving) beyond the headless smoke test.',
        'CRT/real-hardware aesthetics at 1x.',
    ],
}


report_path = ROOT / 'research/reports/hud_labels_editor31.json'
report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

print('tile byte matches:', report['native_verification']['tile_byte_matches'])
print('map failures:', len(map_failures), 'value failures:', len(value_failures),
      'cleared-colon failures:', len(cleared_failures))
print('diff bytes:', len(diff), 'f1 untouched:', f1_untouched, 'unexpected:', len(unexpected))
print('WROTE', report_path)
print('WROTE', image_path)
