"""Prototype alpha31: French status-panel HUD labels (8px bitmap font).

Reuses the proven chain:
  DF8020 = page0 (map tile 0x100+n), DF89BE = page1 (0x200+n),
  DF9BB2 = status template map (32 cols x 63 rows).
Labels are painted 1:1 from the project's PATTERNS with a 1px dark bevel
(value 2 at x-1 and y+1), matching the original embossed style.

Writes work/diagnostics/alpha30_hud_fr.sfc and a PPM preview.
Does NOT touch the shared colon tile 0x148 or the digit tiles 0x50-0x59.
"""
import struct, sys, collections
from pathlib import Path
sys.path.insert(0, 'outputs/treasure_hunter_fr')
from thg_lz import decompress, compress_optimal
from thg_interface import PATTERNS

ROOT = Path('.')
BASE = (ROOT / 'work/reprise_alpha30.sfc').read_bytes()
F0_OFF, F1_OFF, MAP_OFF = 0x2F8020, 0x2F89BE, 0x2F9BB2
F0_CAP = 0x89BE - 0x8020
F1_CAP = 0x941E - 0x89BE
MAP_CAP = 0xA1E3 - 0x9BB2

f0 = bytearray(decompress(BASE, F0_OFF)[0])
f1 = bytearray(decompress(BASE, F1_OFF)[0])
tilemap = bytearray(decompress(BASE, MAP_OFF)[0])

# ---- glyph layout (same metrics as thg_interface, 1:1, 7 rows) ----
def layout8(text, compact=False):
    pts = set()
    cur = 0
    for ch in text:
        if ch == ' ':
            cur += 3
            continue
        if compact and ch == 'M':
            pat = ('101', '111', '111', '101', '101', '101', '101')
        else:
            pat = PATTERNS[ch]
        w = len(pat[0])
        for y in range(7):
            for x in range(w):
                if pat[y][x] == '1':
                    pts.add((cur + x, y))
        cur += w + 1
    return cur, pts

def paint8(font, text, tiles, base, compact=False):
    width, pts = layout8(text, compact)
    maximum = len(tiles) * 8
    if width > maximum:
        raise ValueError(f'{text!r}: {width}px > {maximum}px ({len(tiles)} tiles)')
    px = {}
    for x, y in pts:
        px[x, y] = 3
        if x - 1 >= 0:
            px.setdefault((x - 1, y), 2)
        if y + 1 < 8:
            px.setdefault((x, y + 1), 2)
    for y in range(8):
        for x in range(maximum):
            tile = tiles[x // 8] - base
            addr = tile * 16 + (y % 8) * 2
            mask = 128 >> (x % 8)
            color = px.get((x, y), 0)
            for bit in (0, 1):
                font[addr + bit] = (font[addr + bit] & (255 ^ mask)) | (mask if color & (1 << bit) else 0)
    return width

# ---- reference counts to find reusable tiles ----
refs = collections.Counter()
for off in range(0, len(tilemap) - 1, 2):
    refs[struct.unpack_from('<H', tilemap, off)[0] & 1023] += 1

# (name, page, row, columns, text, compact)
LABELS = [
    ('NIV',      0, 31, [12, 13],             'NIV', False),
    ('PV',       0, 31, [20],                 'PV', False),
    ('PM',       0, 32, [20],                 'PM', True),
    ('ATTAQUE',  0, 34, [2, 3, 4, 5],         'ATTAQUE', False),
    ('VITESSE',  0, 34, [10, 11, 12, 13],     'VITESSE', False),
    ('GARDE AV', 0, 35, [2, 3, 4, 5],         'GARDE AV', False),
    ('CRITIQUE', 0, 35, [9, 10, 11, 12],      'CRITIQUE', False),
    ('GARDE AR', 0, 36, [2, 3, 4, 5],         'GARDE AR', False),
    ('ESQUIVE',  0, 36, [10, 11, 12, 13],     'ESQUIVE', False),
    ('ELEM',     1, 36, [17, 18, 19],         'ELEM', False),
]

# cells whose current tiles become reusable once repointed
target_cells = set()
for _, _, row, cols, _, _ in LABELS:
    for c in cols:
        target_cells.add((row, c))
# CRITIQUE frees col 13 of row 35 (old colon)
target_cells.add((35, 13))

current = collections.Counter()
for r, c in target_cells:
    current[struct.unpack_from('<H', tilemap, r * 64 + c * 2)[0] & 1023] += 1

DIGITS = set(range(0x50, 0x5A))
KEEP = {0x10F, 0x148} | DIGITS

def free_page(data, page, vram_base, vram):
    out = []
    for n in range(256):
        t = (0x100 if page == 0 else 0x200) + n
        if t in KEEP or refs[t] != 0:
            continue
        b = data[n * 16:(n + 1) * 16]
        if any(b):
            continue
        if vram is not None and vram[vram_base + n * 16:vram_base + n * 16 + 16] != b'\x00' * 16:
            continue
        out.append(t)
    return out

vram = (ROOT / 'work/emulation/alpha30_hud_53500/snesVideoRam.bin').read_bytes()

# reusable = currently-target tiles referenced only inside target cells, plus truly free
def reusable(page, data, vram_base):
    lo, hi = (0x100, 0x200) if page == 0 else (0x200, 0x300)
    pool = []
    for t in range(lo, hi):
        if t in KEEP:
            continue
        if refs[t] > 0 and refs[t] == current.get(t, 0) and refs[t] > 0:
            pool.append(t)
        elif refs[t] == 0 and not any(data[(t - lo) * 16:(t - lo + 1) * 16]):
            pool.append(t)
    return pool

pool0 = reusable(0, f0, 0xD000)
pool1 = reusable(1, f1, 0xE000)
print('reusable page0:', len(pool0), [hex(x) for x in pool0])
print('reusable page1:', len(pool1), [hex(x) for x in pool1])

need0 = sum(len(cols) for _, p, _, cols, _, _ in LABELS if p == 0)
need1 = sum(len(cols) for _, p, _, cols, _, _ in LABELS if p == 1)
print('needed page0:', need0, 'page1:', need1)
if need0 > len(pool0) or need1 > len(pool1):
    raise SystemExit('not enough reusable tiles')

alloc0 = iter(pool0)
alloc1 = iter(pool1)

plan = []
for name, page, row, cols, text, compact in LABELS:
    pool = alloc0 if page == 0 else alloc1
    tiles = [next(pool) for _ in cols]
    width = paint8(f0 if page == 0 else f1, text, tiles, 0x100 if page == 0 else 0x200, compact)
    for c, t in zip(cols, tiles):
        struct.pack_into('<H', tilemap, row * 64 + c * 2, 0x2000 | t)
    plan.append((name, row, cols, text, width, tiles))

# blank the freed CRITICAL colon cell and any unused original cells
struct.pack_into('<H', tilemap, 35 * 64 + 13 * 2, 0x210F)

# ---- recompress and verify ----
out = bytearray(BASE)
for off, data, cap, blob in (
        (F0_OFF, f0, F0_CAP, 'f0'),
        (F1_OFF, f1, F1_CAP, 'f1'),
        (MAP_OFF, tilemap, MAP_CAP, 'map')):
    packed = compress_optimal(data)
    if len(packed) > cap:
        raise SystemExit(f'{blob}: {len(packed)} compressed > capacity {cap}')
    if decompress(packed)[0] != bytes(data):
        raise SystemExit(f'{blob}: recompression mismatch')
    out[off:off + len(packed)] = packed
    print(f'{blob}: {len(packed)} / {cap} bytes  ({cap - len(packed)} free)')

dest = ROOT / 'work/diagnostics/alpha30_hud_fr.sfc'
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_bytes(out)

for name, row, cols, text, width, tiles in plan:
    print(f'{name:9s} r{row} cols{cols} width={width}px tiles={[hex(t) for t in tiles]}')
print('WROTE', dest)

# ---- preview PPM (rows 31-36, cols 0-23, 4x, grayscale) ----
SCALE = 4
W = 24 * 8 * SCALE
H = 6 * 8 * SCALE
img = bytearray()
for y in range(H):
    sy = y // SCALE
    tr = 31 + (sy // 8)
    row_off = (sy % 8)
    for x in range(W):
        sx = x // SCALE
        col = sx // 8
        word = struct.unpack_from('<H', tilemap, tr * 64 + col * 2)[0]
        t = word & 1023
        page = 0 if t < 0x200 else 1
        n = (t - 0x100) if page == 0 else (t - 0x200)
        src = f0 if page == 0 else f1
        b0 = src[n * 16 + row_off * 2]
        b1 = src[n * 16 + row_off * 2 + 1]
        v = ((b0 >> (7 - (sx % 8))) & 1) | (((b1 >> (7 - (sx % 8))) & 1) << 1)
        c = 255 if v == 3 else (110 if v == 2 else 0)
        img += bytes((c, c, c))
ppm = ROOT / 'work/hud_fr_preview.ppm'
ppm.write_bytes(b'P6\n%d %d\n255\n' % (W, H) + bytes(img))
print('WROTE', ppm)
