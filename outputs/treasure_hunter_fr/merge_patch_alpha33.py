"""Fusion alpha33 : en.sfc + IPS texte (éditeur) + intro v4 + crédits v1.
Usage : python merge_patch_alpha33.py <en.sfc> <texte.ips> <intro.ips> <credits.ips> <sortie.sfc>
Contrôle les chevauchements entre patches avant application. ROM en sortie hors ZIP.
"""
import sys, struct, hashlib

def parse_ips(path):
    data = open(path, 'rb').read()
    assert data[:5] == b'PATCH'
    recs = []; p = 5
    while data[p:p + 3] != b'EOF':
        o = int.from_bytes(data[p:p + 3], 'big'); n = int.from_bytes(data[p + 3:p + 5], 'big'); p += 5
        if n == 0:
            cnt = int.from_bytes(data[p:p + 2], 'big'); b = data[p + 2]; p += 3
            recs.append((o, cnt, bytes([b]) * cnt))
        else:
            recs.append((o, n, data[p:p + n])); p += n
    assert p + 3 == len(data)
    return recs

def ranges(recs):
    iv = sorted((o, o + n) for o, n, _ in recs); m = []
    for a, b in iv:
        if m and a <= m[-1][1]: m[-1][1] = max(m[-1][1], b)
        else: m.append([a, b])
    return [(a, b) for a, b in m]

def inter(ra, rb):
    out = []; i = j = 0
    while i < len(ra) and j < len(rb):
        a, b = ra[i]; c, dd = rb[j]
        lo, hi = max(a, c), min(b, dd)
        if lo < hi: out.append((lo, hi))
        if b < dd: i += 1
        else: j += 1
    return out

src, ips_t, ips_i, ips_c, out = sys.argv[1:6]
orig = open(src, 'rb').read()
rom = bytearray(orig); allr = []
for name, p in (('texte', ips_t), ('intro', ips_i), ('credits', ips_c)):
    rr = ranges(parse_ips(p))
    for pn, pr in allr:
        ov = inter(rr, pr)
        assert not ov, 'chevauchement %s x %s : %s' % (name, pn, ov)
    for o, n, dat in parse_ips(p):
        assert o + n <= len(rom)
        rom[o:o + n] = dat
    allr.append((name, rr))
    print('%s: %d enregistrements' % (name, len(parse_ips(p))))
open(out, 'wb').write(bytes(rom))
print('ROM: %s (%d o) SHA256 %s' % (out, len(rom), hashlib.sha256(bytes(rom)).hexdigest().upper()))
