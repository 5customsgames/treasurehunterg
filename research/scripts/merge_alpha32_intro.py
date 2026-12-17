# Analyse de chevauchements + fusion alpha32 + intro_cine_fr_v3 sur en.sfc.
# Lecture seule sur les deux IPS (gelés) ; sortie : thg_alpha32_intro_fr.sfc
import sys, struct, hashlib
sys.dont_write_bytecode = True
from pathlib import Path

BASE = Path(r'C:\Users\UniKennY\Documents\Codex\2026-12-01\on-x20\work')
TRANS = Path(r'C:\Users\UniKennY\Documents\ChatGPT\Translation')
sys.path.insert(0, str(BASE))
import intro_lz

EN = BASE / 'roms' / 'en.sfc'
A32 = TRANS / 'outputs' / 'treasure_hunter_fr' / 'treasure_hunter_fr_alpha32.ips'
INTRO = BASE / 'build_intro' / 'intro_cine_fr_v4.ips'
OUT = BASE / 'build_intro' / 'thg_alpha32_intro_fr.sfc'

def parse_ips(path):
    data = Path(path).read_bytes()
    assert data[:5] == b'PATCH', 'pas un IPS'
    recs = []
    p = 5
    while data[p:p + 3] != b'EOF':
        o = int.from_bytes(data[p:p + 3], 'big')
        n = int.from_bytes(data[p + 3:p + 5], 'big')
        p += 5
        if n == 0:  # RLE
            cnt = int.from_bytes(data[p:p + 2], 'big'); b = data[p + 2]; p += 3
            recs.append((o, cnt, bytes([b]) * cnt))
        else:
            recs.append((o, n, data[p:p + n])); p += n
    assert p + 3 == len(data), 'EOF mal place'
    return recs

def ranges(recs):
    """Fusionne les enregistrements en plages [debut, fin)."""
    iv = sorted((o, o + n) for o, n, _ in recs)
    merged = []
    for a, b in iv:
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    return [(a, b) for a, b in merged]

def intersect(ra, rb):
    out = []
    i = j = 0
    while i < len(ra) and j < len(rb):
        a, b = ra[i]; c, d = rb[j]
        lo, hi = max(a, c), min(b, d)
        if lo < hi:
            out.append((lo, hi))
        if b < d: i += 1
        else: j += 1
    return out

ra = parse_ips(A32); rb = parse_ips(INTRO)
print('alpha32: %d enregistrements, %d plages fusionnees' % (len(ra), len(ranges(ra))))
print('intro  : %d enregistrements, %d plages fusionnees' % (len(rb), len(ranges(rb))))
for a, b in ranges(rb):
    print('  intro plage %#08x-%#08x (%d o)' % (a, b, b - a))
ov = intersect(ranges(ra), ranges(rb))
print('CHEVAUCHEMENTS alpha32 x intro:', len(ov))
for a, b in ov:
    print('  %#08x-%#08x (%d octets)' % (a, b, b - a))

orig = EN.read_bytes()
assert hashlib.sha256(orig).hexdigest().upper() == 'AA330A620D0091B82CCCD22C2AC7580C8B78EDAE85A2F7076FAFA918E697EB3B'

rom = bytearray(orig)
for name, recs in (('alpha32', ra), ('intro', rb)):
    for o, n, d in recs:
        assert o + n <= len(rom), '%s hors ROM' % name
        rom[o:o + n] = d
OUT.write_bytes(bytes(rom))
print('ROM fusionnee ecrite: %s (%d o)' % (OUT, len(rom)))
print('SHA256 fusionnee:', hashlib.sha256(bytes(rom)).hexdigest().upper())

# ---------- verification zones intro ----------
TBL = 0x160000
def stream_off(buf, idx):
    return TBL + (struct.unpack_from('<H', buf, TBL + 2 * idx)[0] - 0x8000)

# taille de table lue sur la ROM d'origine : le pointeur idx0 patche n'a plus la meme valeur
ptr0 = struct.unpack_from('<H', orig, TBL)[0]
nent = (ptr0 - 0x8000) // 2
print('table AC:8000 (origine %#x): %d entrees' % (ptr0, nent))
for idx in (0, 3):
    o = stream_off(rom, idx)
    d, used = intro_lz.decode(bytes(rom), o)
    print('  idx%d -> fichier %#06x (AC:%04X), comp=%d o, dec=%d o' % (idx, o, 0x8000 + o - TBL, used, len(d)))

# police attendue a 0x1673F8, tilemap a 0x160016
oF = stream_off(rom, 0); oA = stream_off(rom, 3)
print('police idx0 @ %#06x attendu 0x1673F8: %s' % (oF, oF == 0x1673F8))
print('tilemap idx3 @ %#06x attendu 0x160FAA (v4 tient dans le slot d\'origine): %s' % (oA, oA == 0x160FAA))

# decodage tilemap FR : lignes de tuiles
tmA, _ = intro_lz.decode(bytes(rom), oA)
nfull = len(tmA) // 64 * 64
rows = [tmA[i:i + 64] for i in range(0, nfull, 64)]
lines = 0
for r in range(0, len(rows), 2):
    top = rows[r]; 
    if not any(top[i] for i in range(0, 64, 2)):
        continue
    lines += 1
print('tilemap FR: %d paires de lignes avec texte' % lines)

# les autres blocs de la table sont-ils intacts vs base ?
bad = []
for i in range(nent):
    if i in (0, 3):
        continue
    o = stream_off(orig, i)
    try:
        d0, _ = intro_lz.decode(orig, o)
        d1, _ = intro_lz.decode(bytes(rom), o)
        if d0 != d1:
            bad.append(i)
    except Exception as e:
        bad.append((i, repr(e)))
print('autres blocs table altérés:', bad if bad else 'aucun (intacts)')

# octets alpha32 ecrases par l'intro (conflits reels)
if ov:
    print('CONFLIT: l\'intro a reecrit %d octets modifies par alpha32 (ordre alpha32 puis intro)' % sum(b - a for a, b in ov))
