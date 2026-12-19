# Ajoute dans projet_fr.json un dictionnaire « en » parallele a « lines » pour les
# sections « credits » et « intro » : texte anglais d'origine affiche en reference
# dans l'atelier (onglet Anglais + panneau meta).
#
# Sources :
#  - credits : work/credits/idx4_en_texte.txt (« NN|  texte », decodage phase3_extract.py).
#    Nettoyage documente : [66/00] = guillemet EN -> « " » (convention de
#    transcription_credits_fr.json) ; [65/00] = glyphe non identifie (ETAT_CREDITS.md)
#    -> supprime (idem transcription).
#  - intro : tilemap idx3 de en.sfc, decodage identique a phase3_extract.py /
#    intro_fr_build_v2.py (table 0x160000, dec_at/stream_off, police idx0, 2 o/cellule,
#    moitie TOP sur les rangs pairs = cles de intro.lines, moitie BOT sur rangs impairs ;
#    '.'=BOT 0x75, ','=BOT 0x76, guillemet TOP 0x66 -> « " »).
#
# Reecriture formule A : json.dumps(indent=2, ensure_ascii=False) puis \n -> \r\n,
# sans newline final ; « bottom_bar_pv » reste la derniere cle du fichier.
# Round-trip : retirer les cles « en » ajoutees doit restaurer l'octet-pres l'original.
import json, re, struct, sys
from pathlib import Path

TRANS = Path(r'C:\Users\UniKennY\Documents\ChatGPT\Translation')
CODEX = Path(r'C:\Users\UniKennY\Documents\Codex\2026-12-01\on-x20\work')
PROJET = TRANS / 'outputs' / 'treasure_hunter_fr' / 'projet_fr.json'
TEXTE_CREDITS = TRANS / 'work' / 'credits' / 'idx4_en_texte.txt'

original_bytes = PROJET.read_bytes()
project = json.loads(original_bytes.decode('utf-8'))
assert project.get('format') == 'thg-fr-dialogs-1'

# ---------- credits : idx4_en_texte.txt ----------
credits_en = {}
pattern = re.compile(r'^\s*(\d+)\|\s?(.*)$')
for line in TEXTE_CREDITS.read_text(encoding='utf-8').splitlines():
    match = pattern.match(line)
    if not match:
        continue
    key, text = match.group(1), match.group(2)
    text = text.replace('[66/00]', '"').replace('[65/00]', '')
    assert not re.search(r'\[\d\d/\d\d\]', text), 'marqueur inconnu dans ' + repr(line)
    credits_en[key] = text.strip()  # espaces de centrage d'origine retires, espaces internes conserves
assert set(credits_en) == set(project['credits']['lines']), 'cles credits differentes du texte EN'

# ---------- intro : tilemap idx3 de en.sfc ----------
TBL = 0x160000
orig = (CODEX / 'roms' / 'en.sfc').read_bytes()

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

def stream_off(idx, buf):
    return TBL + (struct.unpack_from('<H', buf, TBL + 2 * idx)[0] - 0x8000)

TOP = {}; BOT = {}
for i, c in enumerate('ABCDEFGHIJKLMNO'): TOP[c] = 0x01 + i; BOT[c] = 0x11 + i
for i, c in enumerate('PQRSTUVWXYZ'): TOP[c] = 0x20 + i; BOT[c] = 0x30 + i
for i, c in enumerate('abcde'): TOP[c] = 0x2B + i; BOT[c] = 0x3B + i
for i, c in enumerate('fghijklmnopqrstu'): TOP[c] = 0x40 + i; BOT[c] = 0x50 + i
for i, c in enumerate('vwxyz'): TOP[c] = 0x60 + i; BOT[c] = 0x70 + i
REV_T = {}
for c, t in TOP.items():
    if t: REV_T.setdefault(t, c)
REV_B = {}
for c, t in BOT.items():
    if t: REV_B.setdefault(t, c)

font, _ = dec_at(orig, stream_off(0, orig))
tilemap, _ = dec_at(orig, stream_off(3, orig))
nfull = len(tilemap) // 64 * 64
assert len(tilemap) - nfull <= 1
rows = [tilemap[i:i + 64] for i in range(0, nfull, 64)]

def decode_pair(rowT, rowB):
    """Moitie TOP (rang pair) + moitie BOT (rang impair) -> texte d'une ligne logique."""
    s = ''
    for cx in range(32):
        tT, aT = rowT[2 * cx], rowT[2 * cx + 1]
        tB, aB = rowB[2 * cx], rowB[2 * cx + 1]
        assert aT == 0x30 and aB == 0x30, 'attribut inattendu %#02x/%#02x' % (aT, aB)
        if tT == 0 and tB == 0: s += ' '; continue
        if tT == 0 and tB == 0x75: s += '.'; continue
        if tT == 0 and tB == 0x76: s += ','; continue
        if tT == 0x66 and tB == 0: s += '"'; continue  # guillemet EN (haut seulement)
        if tT in REV_T: s += REV_T[tT]; continue
        raise AssertionError('paire inconnue [%02X/%02X]' % (tT, tB))
    return s

intro_en = {}
for key in project['intro']['lines']:
    r = int(key)
    assert r % 2 == 0 and r + 1 < len(rows), 'rang intro inattendu ' + key
    intro_en[key] = decode_pair(rows[r], rows[r + 1]).strip()

# ---------- injection : « en » apres « lines », formule A ----------
def with_en(section, en):
    out = {}
    for k, v in section.items():
        out[k] = v
        if k == 'lines': out['en'] = en
    assert 'en' in out
    return out

project['credits'] = with_en(project['credits'], credits_en)
project['intro'] = with_en(project['intro'], intro_en)
assert list(project)[-1] == 'bottom_bar_pv'

contents = json.dumps(project, indent=2, ensure_ascii=False).replace('\n', '\r\n')
new_bytes = contents.encode('utf-8')
assert not new_bytes.endswith(b'\n')

# ---------- verification du round-trip octet-pour-octet du reste ----------
probe = json.loads(new_bytes.decode('utf-8'))
for section in ('credits', 'intro'):
    del probe[section]['en']
restored = json.dumps(probe, indent=2, ensure_ascii=False).replace('\n', '\r\n').encode('utf-8')
assert restored == original_bytes, 'le reste du fichier ne round-tripe pas'

if '--dry-run' in sys.argv:
    print('DRY RUN — credits.en (%d cles) :' % len(credits_en))
    for k, v in credits_en.items(): print('  %2s | %s' % (k, v))
    print('intro.en (%d cles) :' % len(intro_en))
    for k, v in intro_en.items(): print('  %2s | %s' % (k, v))
else:
    PROJET.write_bytes(new_bytes)
    print('OK : credits.en (%d cles) et intro.en (%d cles) ecrits ; round-trip du reste verify.' % (len(credits_en), len(intro_en)))
    print('SHA256 avant : %s' % __import__('hashlib').sha256(original_bytes).hexdigest()[:16])
    print('SHA256 apres : %s' % __import__('hashlib').sha256(new_bytes).hexdigest()[:16])
