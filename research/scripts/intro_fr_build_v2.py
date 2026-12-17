# v2 : IPS seul (pas de .sfc), + verifications (b)-(f). Copie de la logique de intro_fr_build.py (non modifie).
import sys, struct
sys.dont_write_bytecode = True
from collections import Counter
from pathlib import Path

BASE = Path(r'C:\Users\UniKennY\Documents\Codex\2026-12-01\on-x20\work')
sys.path.insert(0, str(BASE))
import intro_lz

OUTD = BASE / 'build_intro'
OUTD.mkdir(exist_ok=True)
orig = (BASE / 'roms' / 'en.sfc').read_bytes()
rom = bytearray(orig)
TBL = 0x160000
FREE_TAIL = (0x1673F8, 0x168000)

def dec_at(buf, p0):
    p = p0; out = bytearray()
    while True:
        c = buf[p]
        if c == 0: return bytes(out), p + 1 - p0
        if c & 0x80:
            n = (c & 0x7F) + 3; dist = buf[p + 1] + 1
            for _ in range(n): out.append(out[-dist])
            p += 2
        else:
            out += buf[p + 1:p + 1 + c]; p += 1 + c

def comp(data):
    N = len(data); INF = 10 ** 9
    cost = [INF] * (N + 1); choice = [None] * (N + 1); cost[N] = 1
    for i in range(N - 1, -1, -1):
        best = INF; ch = None
        for n in range(1, min(127, N - i) + 1):
            c = 1 + n + cost[i + n]
            if c < best: best, ch = c, ('L', n)
        for d in range(1, min(256, i) + 1):
            l = 0
            while l < 130 and i + l < N and data[i + l] == data[i + l - d]: l += 1
            for ll in range(3, l + 1):
                c = 2 + cost[i + ll]
                if c < best: best, ch = c, ('M', ll, d)
        cost[i] = best; choice[i] = ch
    out = bytearray(); i = 0
    while i < N:
        ch = choice[i]
        if ch[0] == 'L':
            out.append(ch[1]); out += data[i:i + ch[1]]; i += ch[1]
        else:
            out.append(0x80 | (ch[1] - 3)); out.append(ch[2] - 1); i += ch[1]
    out.append(0)
    return bytes(out)

def stream_off(idx, buf=None):
    b = rom if buf is None else buf
    return TBL + (struct.unpack_from('<H', b, TBL + 2 * idx)[0] - 0x8000)

font, font_used = dec_at(orig, stream_off(0, orig))
font = bytearray(font)

def getpx(t, r, x):
    return ((t[2 * r] >> (7 - x)) & 1) | (((t[2 * r + 1] >> (7 - x)) & 1) << 1)

def setpx(t, r, x, v):
    m = 1 << (7 - x)
    t[2 * r] = (t[2 * r] & ~m) | (m if v & 1 else 0)
    t[2 * r + 1] = (t[2 * r + 1] & ~m) | (m if v & 2 else 0)

def tile(i): return bytearray(font[i * 16:(i + 1) * 16])
def put_tile(i, t): font[i * 16:(i + 1) * 16] = bytes(t)

TOP = {}; BOT = {}
for i, c in enumerate('ABCDEFGHIJKLMNO'): TOP[c] = 0x01 + i; BOT[c] = 0x11 + i
for i, c in enumerate('PQRSTUVWXYZ'): TOP[c] = 0x20 + i; BOT[c] = 0x30 + i
for i, c in enumerate('abcde'): TOP[c] = 0x2B + i; BOT[c] = 0x3B + i
for i, c in enumerate('fghijklmnopqrstu'): TOP[c] = 0x40 + i; BOT[c] = 0x50 + i
for i, c in enumerate('vwxyz'): TOP[c] = 0x60 + i; BOT[c] = 0x70 + i
TOP[' '] = 0; BOT[' '] = 0
TOP['.'] = 0; BOT['.'] = 0x75
TOP[','] = 0; BOT[','] = 0x76

POOL_ALL = [0x67, 0x68, 0x69, 0x6A, 0x6B, 0x77, 0x78, 0x79, 0x7A, 0x7B, 0x8C, 0x8D, 0x8E, 0x8F]
pool = list(POOL_ALL)
for t in pool: assert not any(tile(t)), hex(t)

ACC = {'\u00f9': ('u', 'grave'), '\u00e9': ('e', 'acute'), '\u00e8': ('e', 'grave'), '\u00e0': ('a', 'grave')}

def add_accent(ch):
    base, kind = ACC[ch]
    t = tile(TOP[base])
    cols = [x for r in range(8) for x in range(8) if getpx(t, r, x)]
    cx = (min(cols) + max(cols)) // 2
    col = Counter(getpx(t, r, x) for r in range(8) for x in range(8) if getpx(t, r, x)).most_common(1)[0][0]
    assert getpx(t, 3, cx) == 0 and getpx(t, 4, cx) == 0
    if kind == 'acute':
        setpx(t, 3, cx + 1, col); setpx(t, 4, cx, col)
    else:
        setpx(t, 3, cx - 1, col); setpx(t, 4, cx, col)
    n = pool.pop(0); put_tile(n, t)
    TOP[ch] = n; BOT[ch] = BOT[base]

def add_apostrophe():
    ref = tile(TOP['l'])
    col = Counter(getpx(ref, r, x) for r in range(8) for x in range(8) if getpx(ref, r, x)).most_common(1)[0][0]
    t = bytearray(16)
    for r in (2, 3, 4): setpx(t, r, 3, col)
    n = pool.pop(0); put_tile(n, t)
    TOP["'"] = n; BOT["'"] = 0

FR_A = {
    0: "Le monde entier est", 2: "une aventure.",
    8: "Telles \u00e9taient les paroles du", 10: "grand chasseur de tr\u00e9sors,", 12: "Gamrius VI.",
    20: "Or, des centaines d'ann\u00e9es ont", 22: "pass\u00e9 depuis les grandes", 24: "guerres d'autrefois.",
    32: "Dans ce monde", 34: "o\u00f9 il n'y avait que de petites", 36: "escarmouches entre pays",
    38: "voisins, les chances de vivre", 40: "une aventure palpitante", 42: "semblaient quasi nulles.",
    48: "Voici l'histoire de deux", 50: "fr\u00e8res, d'une myst\u00e9rieuse",
    52: "fille et d'un \u00e9trange singe,", 54: "partis \u00e0 l'aventure dans un",
    56: "monde qui, \u00e0 l'insu de tous,", 58: "allait changer radicalement.",
}
needed = sorted({c for s in FR_A.values() for c in s if c not in TOP})
for c in needed:
    if c == "'": add_apostrophe()
    elif c in ACC: add_accent(c)
    else: raise SystemExit('caractere non gere: %r' % c)
for s in FR_A.values(): assert len(s) <= 30, s
used_tiles = sorted({TOP[c] for c in needed})
print('tuiles du pool utilisees:', [hex(t) for t in used_tiles])

# ---------- tilemap A ----------
off_a = stream_off(3, orig)
tmA, usedA = dec_at(orig, off_a)
nfull = len(tmA) // 64 * 64
tail = tmA[nfull:]
rows = [bytearray(tmA[i:i + 64]) for i in range(0, nfull, 64)]
blank = bytearray(b'\x00\x30' * 32)
for r in range(len(rows)):
    if any(rows[r][i] for i in range(0, 64, 2)): rows[r] = bytearray(blank)
for r, s in FR_A.items():
    col = (32 - len(s)) // 2
    for k, ch in enumerate(s):
        rows[r][2 * (col + k)] = TOP[ch]
        rows[r + 1][2 * (col + k)] = BOT[ch]
newA = b''.join(bytes(x) for x in rows) + tail
assert len(newA) == len(tmA)

# ---------- (b) conflits de tuiles du pool ----------
ptr0 = struct.unpack_from('<H', orig, TBL)[0]
nent = (ptr0 - 0x8000) // 2
print('(b) table AC:8000 : %d entrees' % nent)
blocks = {}
for i in range(nent):
    try:
        o = stream_off(i, orig)
        d, u = intro_lz.decode(orig, o)
        blocks[i] = (o, u - o, d)
    except Exception as e:
        print('  idx%d illisible: %r' % (i, e))
poolset = set(POOL_ALL)
conflicts = []
for i, (o, ln, d) in sorted(blocks.items()):
    if i == 0: continue
    cnt = Counter(); tot = 0
    for k in range(0, len(d) - 1, 2):
        lo, hi = d[k], d[k + 1]
        if lo in poolset and (hi & 3) == 0:
            cnt[lo] += 1; tot += 1
    tag = ''
    if i != 3 and tot: conflicts.append((i, dict((hex(a), b) for a, b in cnt.items()))); tag = ' <-- REFS'
    print('  idx%02d off=%#x comp=%d dec=%d refs_pool(mots)=%d%s' % (i, o, ln, len(d), tot, tag))
print('(b) blocs potentiellement en conflit (hors police idx0 et intro idx3):', conflicts or 'aucun')

# ---------- reecriture ROM ----------
free = [FREE_TAIL]
assert all(rom[a] == 0xFF for a in range(*FREE_TAIL))
placed = {}
allowed = [(TBL + 2 * 0, TBL + 2 * 0 + 2), (TBL + 6, TBL + 8)]

def place(idx, data, name):
    off = stream_off(idx, orig)
    _, old = dec_at(orig, off)
    c = comp(data)
    allowed.append((off, off + old))
    if len(c) <= old:
        rom[off:off + old] = c + b'\xff' * (old - len(c))
        placed[idx] = (off, len(c)); return c
    for i, (a, b) in enumerate(free):
        if b - a >= len(c):
            rom[a:a + len(c)] = c
            struct.pack_into('<H', rom, TBL + 2 * idx, 0x8000 + (a - TBL))
            free[i] = (a + len(c), b)
            rom[off:off + old] = b'\xff' * old
            allowed.append((a, a + len(c)))
            free.append((off, off + old))
            placed[idx] = (a, len(c)); return c
    raise SystemExit('plus de place pour ' + name)

cF = place(0, bytes(font), 'police')
cA = place(3, newA, 'tilemap A')

# ---------- (c) validation via intro_lz.decode ----------
assert intro_lz.decode(cA, 0)[0] == newA, 'tilemap FR: decode != attendu'
assert intro_lz.decode(cF, 0)[0] == bytes(font), 'police: decode != attendu'
print('(c) OK: bloc tilemap FR (%d o comprimes, ancien %d) et police (%d o, ancien %d) == attendus via intro_lz.decode' % (len(cA), usedA, len(cF), font_used))
for idx, (o, ln) in placed.items():
    print('    idx%d -> fichier %#x (AC:%04X), %d octets' % (idx, o, 0x8000 + o - TBL, ln))

# ---------- IPS ----------
diffs = [i for i in range(len(rom)) if rom[i] != orig[i]]
runs = []
for i in diffs:
    if runs and i - runs[-1][1] <= 6: runs[-1][1] = i + 1
    else: runs.append([i, i + 1])
ips = bytearray(b'PATCH')
for a, b in runs:
    ips += struct.pack('>I', a)[1:] + struct.pack('>H', b - a) + bytes(rom[a:b])
ips += b'EOF'
ipsp = OUTD / 'intro_cine_fr_v2.ips'
ipsp.write_bytes(bytes(ips))
print('IPS: %d enreg., %d octets, %d modifies -> %s' % (len(runs), len(ips), len(diffs), ipsp.name))

# ---------- (e) controle IPS ----------
recs = []; p = 5; data = bytes(ips)
while data[p:p + 3] != b'EOF':
    o = int.from_bytes(data[p:p + 3], 'big'); n = int.from_bytes(data[p + 3:p + 5], 'big'); p += 5
    assert n > 0, 'RLE/taille 0 inattendu'
    recs.append((o, n, data[p:p + n])); p += n
assert p + 3 == len(data)
ok = True
for k, (o, n, _) in enumerate(recs):
    if o + n > len(orig): ok = False; print('  HORS ROM', hex(o))
    if o == 0x454F46: ok = False; print('  offset == EOF')
    if k and recs[k - 1][0] + recs[k - 1][1] > o: ok = False; print('  chevauchement', hex(o))
bad = [i for i in diffs if not any(a <= i < b for a, b in allowed)]
if bad: ok = False; print('  octets modifies hors zones autorisees:', len(bad), hex(bad[0]))
# les slots modifies ne doivent pas empieter sur d'autres blocs de la table
for i, (o, ln, _) in blocks.items():
    if i in (0, 3): continue
    for a, b in allowed:
        if a < o + ln and o < b and not (a == TBL and b <= TBL + 8): ok = False; print('  empiete sur idx', i)
print('(e)', 'OK' if ok else 'ECHEC', '- %d records, ROM=%d o, zones modifiees dans slots idx0/idx3 + queue libre + pointeurs' % (len(recs), len(orig)))

# ---------- (f) aller-retour sur copie memoire ----------
test = bytearray(orig)
for o, n, b in recs: test[o:o + n] = b
assert bytes(test) == bytes(rom)
d3, _ = intro_lz.decode(bytes(test), stream_off(3, test))
d0, _ = intro_lz.decode(bytes(test), stream_off(0, test))
assert d3 == newA and d0 == bytes(font)
rest_ok = all(intro_lz.decode(bytes(test), stream_off(i, test))[0] == blocks[i][2] for i in blocks if i not in (0, 3))
print('(f) OK: IPS applique en memoire, tilemap FR et police relues == attendues; autres blocs table intacts:', rest_ok)

# ---------- (d) PNG ----------
from PIL import Image
PAL = [(0, 0, 0), (96, 96, 96), (176, 176, 176), (255, 255, 255)]
SC = 3
fnt = bytes(font)
def render_rows(rr):
    img = Image.new('RGB', (256, len(rr) * 8))
    px = img.load()
    for ry, row in enumerate(rr):
        for cx in range(32):
            ti = row[2 * cx] | ((row[2 * cx + 1] & 3) << 8)
            t = fnt[ti * 16:(ti + 1) * 16]
            if len(t) < 16: continue
            for y in range(8):
                for x in range(8):
                    px[cx * 8 + x, ry * 8 + y] = PAL[getpx(t, y, x)]
    return img
txt = [r for r in range(len(rows)) if any(rows[r][i] for i in range(0, 64, 2))]
bands = []
for r in txt:
    if bands and r - bands[-1][1] <= 4: bands[-1][1] = r
    else: bands.append([r, r])
imgs = [render_rows(rows[max(0, a - 1):b + 3]).resize((256 * SC, (min(len(rows), b + 3) - max(0, a - 1)) * 8 * SC), Image.NEAREST) for a, b in bands]
H = sum(i.height for i in imgs) + 6 * (len(imgs) - 1)
out = Image.new('RGB', (256 * SC, H), (60, 0, 60))
y = 0
for im in imgs:
    out.paste(im, (0, y)); y += im.height + 6
pngp = OUTD / 'intro_fr_v2_preview.png'
out.save(pngp)
print('(d) PNG: %s (%d bandes, %dx%d)' % (pngp, len(bands), out.width, out.height))
