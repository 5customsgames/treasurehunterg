"""Prototype PV32: « PV » for the bottom action bar (replaces « HP »).

Base: work/treasure_hunter_fr_alpha31.sfc (SHA256 8b50ac64...).

The bottom action bar (template DF9BB2 row 2, cells c8/c9) currently shows
« HP » using page0 tiles 0x140 (H) and 0x141 (P). This prototype repaints
those two tiles to show « PV » (French for HP = points de vie):

  * t040 (0x140) := copy of t041  -> the native thick embossed P
  * t041 (0x141) := copy of 0x1D6 -> the native thick embossed V

The V source (0x1D6) was verified a genuine font glyph: it sits in the
page0 n=0xD0..0xDF block of complete same-style glyphs (R/U/A/2/I/0/V/M/Q/1/
5/.../L/E), is unreferenced by the DF9BB2 template nor by any runtime VRAM
dump, and copying (not moving) it leaves the source byte-intact.

Only f0 (page0 font, DF8020) changes. The tilemap (DF9BB2) is untouched:
cells c8/c9 still reference 0x140/0x141, so the engine paints « PV » there
in both exploration and battle (the engine writes the same indices).

Safety demonstrated beforehand (see labels_hors_panneau_audit32.json):
  * 0x140/0x141 CHR bitmaps are runtime == static in both the exploration
    (frame 53500, alpha31) and battle (frame 53810, alpha29) dumps -> the
    engine never rewrites them, so the repaint will be visible.
  * 0x140/0x141 are referenced only by template row 2 c8/c9 (bottom bar) and
    the battle bottom bar; the bg0/bg2/bg3 hits are world-tileset false
    positives (different CHR base/palette) -> no other word is corrupted.
  * alpha31 left 0x140/0x141 and 0x1D6 byte-identical to EN -> sources intact.
  * the alpha31 status panel does NOT use 0x140/0x141 -> panel unaffected.

Writes work/bottom_bar_pv32_candidate.sfc and PPM/PNG previews. Does NOT
touch f1, the tilemap, the digit tiles 0x50-0x59, the name scratch tiles
0x60-0x69, the shared colon 0x148, or the engine-drawn rings 0x4D-0x4F.
"""
import struct
import sys
from pathlib import Path

sys.path.insert(0, 'outputs/treasure_hunter_fr')
from thg_lz import decompress, compress_optimal

ROOT = Path('.')
BASE = (ROOT / 'work/treasure_hunter_fr_alpha31.sfc').read_bytes()
F0_OFF = 0x2F8020
F0_CAP = 0x89BE - 0x8020          # 2462 bytes reserved for the f0 stream
MAP_OFF = 0x2F9BB2

T_H, T_P, T_V_SRC = 0x40, 0x41, 0xD6   # page0 tile indices (map tile = 0x100+n)
# native digit tiles used by the engine for the value cells (runtime proof:
# bottom bar r23 c12-c16 = 0x156 0x152 0x147 0x156 0x152 == "62/62")
T_DIGITS = {0x150 + d: str(d) for d in range(10)}
T_SLASH = 0x147

f0 = bytearray(decompress(BASE, F0_OFF)[0])
tilemap = bytearray(decompress(BASE, MAP_OFF)[0])


def art(d):
    return [''.join('.123'[(d[y * 2] >> (7 - x)) & 1 |
                          (((d[y * 2 + 1] >> (7 - x)) & 1) << 1)]
                    for x in range(8)) for y in range(8)]


# ---- pre-flight assertions (demonstrated invariants) ----
assert f0[T_H * 16:(T_H + 1) * 16] != f0[T_P * 16:(T_P + 1) * 16], 'H != P expected'
assert any(f0[T_V_SRC * 16:(T_V_SRC + 1) * 16]), 'V source must be non-empty'
# tilemap row 2 c8/c9 must still point at 0x140/0x141 before we touch anything
w8 = struct.unpack_from('<H', tilemap, 2 * 64 + 8 * 2)[0]
w9 = struct.unpack_from('<H', tilemap, 2 * 64 + 9 * 2)[0]
assert (w8 & 1023) == 0x140 and (w9 & 1023) == 0x141, 'unexpected tilemap refs'

# ---- repaint: t040 := P (from t041), t041 := V (from 0x1D6) ----
P = bytes(f0[T_P * 16:(T_P + 1) * 16])          # native thick P  (read first!)
V = bytes(f0[T_V_SRC * 16:(T_V_SRC + 1) * 16])  # native thick V
f0[T_H * 16:(T_H + 1) * 16] = P                 # H slot -> P
f0[T_P * 16:(T_P + 1) * 16] = V                 # P slot -> V

# ---- recompress f0 only, with capacity guard + roundtrip ----
packed = compress_optimal(f0)
if len(packed) > F0_CAP:
    raise SystemExit(f'f0: {len(packed)} compressed > capacity {F0_CAP}')
if decompress(packed)[0] != bytes(f0):
    raise SystemExit('f0: recompression mismatch')

out = bytearray(BASE)
out[F0_OFF:F0_OFF + len(packed)] = packed
dest = ROOT / 'work/bottom_bar_pv32_candidate.sfc'
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_bytes(out)

print('t040 (old H slot) now = P:')
for r in art(f0[T_H * 16:(T_H + 1) * 16]):
    print('   ', r)
print('t041 (old P slot) now = V:')
for r in art(f0[T_P * 16:(T_P + 1) * 16]):
    print('   ', r)
print(f'f0: {len(packed)} / {F0_CAP} bytes  ({F0_CAP - len(packed)} free)')
print('WROTE', dest)


# ---- preview 1: honest static template rows 2-3, cols 6-18 ----
def render_ppm(cells, path, scale=6):
    """cells: list of (page0_tile_index) to render left-to-right, 8px each."""
    W = len(cells) * 8 * scale
    H = 8 * scale
    img = bytearray()
    for y in range(H):
        sy = y // scale
        for x in range(W):
            sx = x // scale
            t = cells[sx // 8]
            n = t - 0x100
            b0 = f0[n * 16 + sy * 2]
            b1 = f0[n * 16 + sy * 2 + 1]
            v = ((b0 >> (7 - (sx % 8))) & 1) | (((b1 >> (7 - (sx % 8))) & 1) << 1)
            c = 255 if v == 3 else (110 if v == 2 else 0)
            img += bytes((c, c, c))
    Path(path).write_bytes(b'P6\n%d %d\n255\n' % (W, H) + bytes(img))
    print('WROTE', path)


# preview 2: synthetic « PV 62/62 » strip from the real tile bitmaps
cells = [0x140, 0x141, 0x100, 0x156, 0x152, 0x147, 0x156, 0x152]
render_ppm(cells, 'work/bottom_bar_pv32_strip.ppm')

# preview 3: the two repainted tiles next to native digits, for style check
render_ppm([0x140, 0x141, 0x100, 0x156, 0x150, 0x147, 0x152],
           'work/bottom_bar_pv32_style.ppm')

# convert PPM -> PNG if PIL is available
try:
    from PIL import Image
    for ppm in ('work/bottom_bar_pv32_strip.ppm', 'work/bottom_bar_pv32_style.ppm'):
        Image.open(ppm).save(ppm.replace('.ppm', '.png'))
        print('WROTE', ppm.replace('.ppm', '.png'))
except ImportError:
    print('PIL not available; PPM previews only')