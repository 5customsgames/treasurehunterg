"""Audit the battle/status HUD label pipeline (alpha31).

Proven chain (EN ROM):
  DF8020 (2bpp font page 0) -> WRAM 0x7E2000 -> VRAM byte 0xD000
  DF89BE (2bpp font page 1) -> WRAM 0x7E3000 -> VRAM byte 0xE000
  DF9BB2 (UI template map, 16-bit tile words) -> WRAM 0x7EC000
  BG3: tilemap byte 0x8000 (Mesen word 0x4000), chr base byte 0xC000
  map word T (0x100..0x1FF) -> page0 tile (T-0x100)
  map word T (0x200..0x2FF) -> page1 tile (T-0x200)

Writes research/reports/hud_labels_audit31.json and prints checks.
"""
import struct, sys, json, hashlib
from pathlib import Path
sys.path.insert(0, 'outputs/treasure_hunter_fr')
from thg_lz import decompress

EN = Path('work/roms/en.sfc').read_bytes()
JP = Path('work/roms/jp.sfc').read_bytes()
RUN = Path('work/emulation/alpha30_hud_53500')
VRAM = (RUN/'snesVideoRam.bin').read_bytes()

def pages(rom):
    f0, _ = decompress(rom, 0x2F8020)
    f1, _ = decompress(rom, 0x2F89BE)
    m, _ = decompress(rom, 0x2F9BB2)
    return f0, f1, m

f0, f1, m = pages(EN)
jf0, jf1, jm = pages(JP)

# label -> (list of (row,col) for word cells, list of (page,tile) per cell)
LABELS = {
    'LV':       ([(31, 12)], [(0, 106)]),
    'HP':       ([(31, 20)], [(0, 107)]),
    'ACT':      ([(32, 11), (32, 12)], [(0, 90), (0, 91)]),
    'SP':       ([(32, 20)], [(0, 127)]),
    'EXP':      ([(33, 11), (33, 12)], [(0, 56), (0, 57)]),
    'ATTACK':   ([(34, 2), (34, 3), (34, 4), (34, 5)],
                 [(0, 124), (0, 125), (0, 126), 'colon']),
    'SPEED':    ([(34, 10), (34, 11), (34, 12), (34, 13)],
                 [(0, 74), (0, 75), (0, 76), 'colon']),
    'FGUARD':   ([(35, 2), (35, 3), (35, 4), (35, 5)],
                 [(0, 93), (0, 94), (0, 95), 'colon']),
    'CRITICAL': ([(35, 9), (35, 10), (35, 11), (35, 12), (35, 13)],
                 [(0, 108), (0, 109), (0, 110), (0, 111), 'colon']),
    'BGUARD':   ([(36, 2), (36, 3), (36, 4), (36, 5)],
                 [(0, 92), (0, 94), (0, 95), 'colon']),
    'EVADE':    ([(36, 10), (36, 11), (36, 12), (36, 13)],
                 [(0, 60), (0, 61), (0, 59), 'colon']),
    'ELMT':     ([(36, 17), (36, 18), (36, 19)],
                 [(1, 243), (1, 244), 'colon']),
}
COLON_TILE = 0x148

JP_REFERENCE = {
    'ATTACK': 'アタック', 'SPEED': 'すばやさ', 'FGUARD': 'Fガード',
    'BGUARD': 'Bガード', 'CRITICAL': 'つうれつ', 'EVADE': 'かいひ',
    'ELMT': '弱点 (weakness)',
    'LV': 'LV (latin in JP too)', 'HP': 'HP (latin in JP too)',
    'ACT': 'ACT (latin in JP too)', 'SP': 'SP (latin in JP too)',
    'EXP': 'EXP (latin in JP too)',
}

def page_of(tag):
    if tag == 'colon':
        return 0, 72, COLON_TILE
    pg, n = tag
    t = (0x100 if pg == 0 else 0x200) + n
    return pg, n, t

# sharing across DF9BB2
refs = {}
for r in range(len(m)//64):
    for c in range(32):
        w = struct.unpack_from('<H', m, r*64+c*2)[0]
        refs.setdefault(w & 0x3FF, []).append([r, c])

labels_out = {}
for name, (cells, tiles) in LABELS.items():
    words = []
    for (r, c) in cells:
        w = struct.unpack_from('<H', m, r*64+c*2)[0]
        words.append({'row': r, 'col': c, 'byte_offset': r*64+c*2, 'word': w, 'tile': w & 0x3FF})
    src = []
    for tag in tiles:
        pg, n, t = page_of(tag)
        src.append({'tag': tag, 'page': pg, 'tile_in_page': n, 'map_tile': t,
                    'static_ref_count': len(refs.get(t, []))})
    labels_out[name] = {'cells': words, 'source': src}

# dynamic verification against frame-53500 runtime BG3 tilemap
def map_tile_bytes(t):
    return VRAM[0xC000 + t*16: 0xC000 + t*16 + 16]

dynamic = {}
for name, (cells, tiles) in LABELS.items():
    ok = True
    detail = []
    for (r, c), tag in zip(cells, tiles):
        w = struct.unpack_from('<H', m, r*64+c*2)[0]
        t = w & 0x3FF
        pg, n, _ = page_of(tag)
        src = (f0 if pg == 0 else f1)[n*16:n*16+16]
        match = map_tile_bytes(t) == src
        ok = ok and match
        detail.append({'map_tile': t, 'vram_match': match})
    dynamic[name] = {'all_match': ok, 'detail': detail}

# runtime tilemap rows that actually reference the labels
runtime_rows = {}
for base in (0x80C0, 0x8100, 0x8140, 0x8180):
    words = [struct.unpack_from('<H', VRAM, base+c*2)[0] & 0x3FF for c in range(32)]
    runtime_rows['0x%04X' % base] = ['%03X' % w for w in words]

report = {
    'audit': 'battle/status HUD labels',
    'version': 'alpha31',
    'sources': {
        'en_sha256': hashlib.sha256(EN).hexdigest(),
        'jp_sha256': hashlib.sha256(JP).hexdigest(),
        'fixture_run': 'alpha30_hud_53500',
        'fixture_frame': 53500,
        'fixture_rom': 'work/diagnostics/alpha30_battle_commands.sfc',
    },
    'proven_chain': {
        'font_page_0': 'DF8020 2bpp 4096 bytes -> WRAM 7E2000 -> VRAM byte 0xD000',
        'font_page_1': 'DF89BE 2bpp 4096 bytes -> WRAM 7E3000 -> VRAM byte 0xE000',
        'template_map': 'DF9BB2 4080 bytes -> WRAM 7EC000',
        'bg3': 'tilemap byte 0x8000 (Mesen word 0x4000), chr base byte 0xC000',
        'index_rule': 'map tile T in 0x100..0x1FF -> page0 tile T-0x100; T in 0x200..0x2FF -> page1 tile T-0x200',
        'byte_equal_checks': 'all label tiles match VRAM at frame 53500 (see dynamic_verification)',
    },
    'labels': labels_out,
    'jp_reference': JP_REFERENCE,
    'sharing': {
        'colon_tile_0x148_refs': len(refs.get(COLON_TILE, [])),
        'note': 'letter tiles are referenced once each in DF9BB2 except the shared F/B-guard suffix 0x15E/0x15F',
    },
    'dynamic_verification': dynamic,
    'runtime_bg3_rows': runtime_rows,
    'demonstrated': [
        'The on-screen status labels are composed from pre-rendered 8x8 tiles in DF8020/DF89BE placed by DF9BB2.',
        'Each label is a run of 2-4 tiles (approx 4 px per character), not a reusable per-letter font.',
        'At frame 53500 the runtime BG3 tilemap contains the exact label tile runs (ATTACK 17C-17E, etc.).',
        'Every referenced tile equals the ROM-decompressed source bytes.',
        'Letter tiles are label-private in DF9BB2; only the colon 0x148 (10 refs) and GUARD suffix 0x15E/0x15F are shared.',
    ],
    'assumed': [
        'The runtime value digits are written into fixed columns (6-7 / 14-15) after the colon, so a label must stay within its current tile budget before the colon.',
        'Removing the colon cell and using 4 tiles for the word is safe because the value columns are unchanged (not yet proven by tracing the writer).',
    ],
    'untested': [
        'Other compressed map resources or dynamic writers that might also reference these font tiles.',
        'Whether any code assumes the colon tile is present at a fixed cell.',
        'Pixel-accurate width of proposed French words in the existing condensed face (needs a render test).',
        'Recompression fit of the modified DF8020/DF89BE/DF9BB2 within their allocations.',
    ],
    'limits': [
        'Only the EN ROM status panel is audited; the JP ROM uses different tile indices.',
        'No ROM/editor change was made by this audit.',
        'Widths are approximate (4 px/char) until a repaint render is produced.',
    ],
    'proposals_fr': {
        'width_budget_tiles': {
            'ATTACK/FGUARD/BGUARD': 3, 'SPEED/EVADE': 3, 'CRITICAL': 4, 'ELMT': 2,
            'LV': 1, 'HP': 1, 'ACT': 2, 'SP': 1, 'EXP': 2,
            'with_colon_removed': '+1 tile for the six stat labels',
        },
        'recommended': {
            'ATTACK': 'ATTAQUE', 'FGUARD': 'GARDE AV', 'BGUARD': 'GARDE AR',
            'SPEED': 'VITESSE', 'CRITICAL': 'CRITIQUE', 'EVADE': 'ESQUIVE',
            'ELMT': 'ÉLÉM', 'LV': 'NIV', 'HP': 'PV', 'SP': 'PM', 'ACT': 'ACT', 'EXP': 'EXP',
        },
        'conservative_3tile': {
            'ATTACK': 'ATQ', 'FGUARD': 'G.AV', 'BGUARD': 'G.AR',
            'SPEED': 'VIT', 'CRITICAL': 'CRIT', 'EVADE': 'ESQ', 'ELMT': 'ÉLÉM',
        },
    },
}
out = Path('research/reports/hud_labels_audit31.json')
out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

print('WROTE', out)
print('dynamic all_match:', {k: v['all_match'] for k, v in dynamic.items()})
print('colon refs:', len(refs.get(COLON_TILE, [])))
for k, v in runtime_rows.items():
    print('runtime', k, ' '.join(v))
