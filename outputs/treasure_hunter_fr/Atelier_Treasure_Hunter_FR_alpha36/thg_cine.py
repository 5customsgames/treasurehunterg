"""Patches cinéma intégrés au build : intro (tilemap idx3 + police idx0) et crédits de fin (grille idx4).

Portage strict de research/scripts/intro_fr_build_v2.py et work/credits/credits_build.py
(IPS vérifiés : intro_cine_fr_v4.ips d5a82a09…, credits_cine_fr_v1.ips 06453585…,
fusion manuelle thg_alpha33.sfc 4da69526…). Ces deux scripts restent les outils de
vérification croisée ; la logique est reprise telle quelle, sans réinvention :
codec LZ maison (dec_at/comp), table 0x160000, police idx0, cartographie TOP/BOT
validée Mesen (phase3_extract.py).

Ordre d'application (identique à la fusion manuelle validée) : texte (build_project)
puis apply_intro puis apply_credits. Les zones écrites n'ont aucun recouvrement.

Point important — police des accents : apply_intro réécrit la police idx0 avec les
tuiles d'accents/apostrophe allouées dans son pool. apply_credits alloue ses tuiles
dans le MÊME pool avec la MÊME dérivation (mêmes caractères triés -> mêmes tuiles,
0x67/0x68/0x69) mais n'écrit PAS la police (comportement du script credits_build.py
validé) : sa grille référence les tuiles déposées par apply_intro. apply_credits
vérifie donc que chaque tuile accentuée référencée par la grille est bien non vide
dans la police finale ; en l'absence de section « intro », toute accentuation est
refusée explicitement.
"""
import struct

TBL = 0x160000
INTRO_FREE = (0x1673F8, 0x168000)   # file libre réservée à l'intro si la police ne tient plus dans son slot
CREDITS_FREE = 0x163C26             # zone de relocalisation de la grille idx4 si elle dépasse son slot
GUIL = 0x66                         # guillemet EN (rang supérieur seulement, comme la source idx4)
INTRO_LINE_MAX = 30
CREDITS_LINE_MAX = 32
ACC = {'ù': ('u', 'grave'), 'é': ('e', 'acute'), 'è': ('e', 'grave'), 'à': ('a', 'grave')}
INTRO_POOL = [0x67, 0x68, 0x69, 0x6A, 0x6B, 0x77, 0x78, 0x79, 0x7A, 0x7B, 0x8C, 0x8D, 0x8E, 0x8F]
CREDITS_POOL = [0x67, 0x68, 0x69, 0x6A, 0x6B]


def dec_at(buf, p0):
    """LZSS maison : littéral 1..127, copie (n+3, dist+1), 0 = fin. Retourne (données, longueur compressée)."""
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
    """Compresseur optimal littéraux/copies — identical à credits_build.py / intro_fr_build_v2.py."""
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


def stream_off(idx, buf):
    return TBL + (struct.unpack_from('<H', buf, TBL + 2 * idx)[0] - 0x8000)


def glyph_tables():
    """Cartographie TOP/BOT des moitiés de glyphes 8x16 (source : intro_fr_build_v2.py, validée Mesen)."""
    TOP = {}; BOT = {}
    for i, c in enumerate('ABCDEFGHIJKLMNO'): TOP[c] = 0x01 + i; BOT[c] = 0x11 + i
    for i, c in enumerate('PQRSTUVWXYZ'): TOP[c] = 0x20 + i; BOT[c] = 0x30 + i
    for i, c in enumerate('abcde'): TOP[c] = 0x2B + i; BOT[c] = 0x3B + i
    for i, c in enumerate('fghijklmnopqrstu'): TOP[c] = 0x40 + i; BOT[c] = 0x50 + i
    for i, c in enumerate('vwxyz'): TOP[c] = 0x60 + i; BOT[c] = 0x70 + i
    TOP[' '] = 0; BOT[' '] = 0
    TOP['.'] = 0; BOT['.'] = 0x75
    TOP[','] = 0; BOT[','] = 0x76
    return TOP, BOT


def _getpx(t, r, x):
    return ((t[2 * r] >> (7 - x)) & 1) | (((t[2 * r + 1] >> (7 - x)) & 1) << 1)


def _setpx(t, r, x, v):
    m = 1 << (7 - x)
    t[2 * r] = (t[2 * r] & ~m) | (m if v & 1 else 0)
    t[2 * r + 1] = (t[2 * r + 1] & ~m) | (m if v & 2 else 0)


def _add_accent(font, TOP, BOT, pool, ch):
    from collections import Counter
    base, kind = ACC[ch]
    t = bytearray(font[TOP[base] * 16:(TOP[base] + 1) * 16])
    cols = [x for r in range(8) for x in range(8) if _getpx(t, r, x)]
    cx = (min(cols) + max(cols)) // 2
    col = Counter(_getpx(t, r, x) for r in range(8) for x in range(8) if _getpx(t, r, x)).most_common(1)[0][0]
    assert _getpx(t, 3, cx) == 0 and _getpx(t, 4, cx) == 0
    if kind == 'acute':
        _setpx(t, 3, cx + 1, col); _setpx(t, 4, cx, col)
    else:
        _setpx(t, 3, cx - 1, col); _setpx(t, 4, cx, col)
    n = pool.pop(0)
    font[n * 16:(n + 1) * 16] = bytes(t)
    TOP[ch] = n; BOT[ch] = BOT[base]


def _add_apostrophe(font, TOP, BOT, pool):
    from collections import Counter
    ref = bytearray(font[TOP['l'] * 16:(TOP['l'] + 1) * 16])
    col = Counter(_getpx(ref, r, x) for r in range(8) for x in range(8) if _getpx(ref, r, x)).most_common(1)[0][0]
    t = bytearray(16)
    for r in (2, 3, 4): _setpx(t, r, 3, col)
    n = pool.pop(0)
    font[n * 16:(n + 1) * 16] = bytes(t)
    TOP["'"] = n; BOT["'"] = 0


def _place(result, orig, idx, data, free):
    """Écrit `data` (compressée) dans le slot idx : sur place si elle tient, sinon file libre + pointeur.
    Retourne (écrits [(offset, longueur)], détails de placement). Identique à place() des scripts sources."""
    off = stream_off(idx, orig)
    _, old = dec_at(orig, off)
    c = comp(data)
    writes = []
    if len(c) <= old:
        result[off:off + old] = c + b'\xff' * (old - len(c))
        writes.append((off, old))
        return writes, dict(slot=off, old_compressed=old, compressed=len(c), relocated=False)
    for i, (a, b) in enumerate(free):
        if b - a >= len(c):
            result[a:a + len(c)] = c
            struct.pack_into('<H', result, TBL + 2 * idx, 0x8000 + (a - TBL))
            free[i] = (a + len(c), b)
            result[off:off + old] = b'\xff' * old
            writes += [(a, len(c)), (TBL + 2 * idx, 2), (off, old)]
            return writes, dict(slot=off, old_compressed=old, compressed=len(c), relocated=True, placed_at=a)
    raise ValueError('Plus de place pour le bloc idx%d (%d octets compressés).' % (idx, len(c)))


def _font_for(orig, pool, texts, maximum, label, extra=()):
    """Police idx0 d'origine + tuiles d'accents/apostrophe pour les caractères manquants.
    `extra` : marqueurs internes à ignorer (ex. '\\x06' = guillemet des crédits).
    Retourne (police, TOP, BOT, dictionnaire caractère -> tuile des glyphes ajoutés)."""
    TOP, BOT = glyph_tables()
    font = bytearray(dec_at(orig, stream_off(0, orig))[0])
    for t in pool:
        assert not any(font[t * 16:(t + 1) * 16]), 'tuile pool déjà utilisée : %#02x' % t
    added = {}
    needed = sorted({c for s in texts for c in s if c not in TOP and c not in ACC and c != "'" and c not in extra})
    if needed:
        raise ValueError('%s : caractère(s) non géré(s) par la police cinéma : %s' % (label, ' '.join(needed)))
    for s in texts:
        if len(s) > maximum:
            raise ValueError('%s : ligne de %d caractères pour un maximum de %d.' % (label, len(s), maximum))
    required = sorted({c for s in texts for c in s if c not in TOP and c not in extra})
    for c in required:
        if c == "'":
            _add_apostrophe(font, TOP, BOT, pool); added[c] = TOP["'"]
        elif c in ACC:
            _add_accent(font, TOP, BOT, pool, c); added[c] = TOP[c]
        else:
            raise ValueError('%s : caractère non géré : %r' % (label, c))
    return font, TOP, BOT, added


def apply_intro(orig, result, project):
    """Intro FR : efface la tilemap idx3 EN, écrit les lignes FR (section projet « intro »),
    réécrit la police idx0 avec les accents. Lit dans `orig` (ROM source), écrit dans `result`.
    Retourne un dict de rapport avec les zones écrites."""
    section = project.get('intro') or {}
    FR = {int(k): v for k, v in (section.get('lines') or {}).items()}
    if not FR:
        raise ValueError('Section intro sans lignes : rien à construire.')
    font, TOP, BOT, _ = _font_for(orig, list(INTRO_POOL), FR.values(), INTRO_LINE_MAX, 'intro')
    off3 = stream_off(3, orig)
    tm, _ = dec_at(orig, off3)
    nfull = len(tm) // 64 * 64
    tail = tm[nfull:]
    rows = [bytearray(tm[i:i + 64]) for i in range(0, nfull, 64)]
    blank = bytearray(b'\x00\x30' * 32)
    for r in range(len(rows)):
        if any(rows[r][i] for i in range(0, 64, 2)): rows[r] = bytearray(blank)
    for r, s in FR.items():
        if r + 1 >= len(rows):
            raise ValueError('intro : rang %d hors tilemap.' % r)
        col = (32 - len(s)) // 2
        for k, ch in enumerate(s):
            rows[r][2 * (col + k)] = TOP[ch]
            rows[r + 1][2 * (col + k)] = BOT[ch]
    newA = b''.join(bytes(x) for x in rows) + tail
    assert len(newA) == len(tm)
    free = [list(INTRO_FREE)]
    writes = []
    w0, d0 = _place(result, orig, 0, bytes(font), free)
    writes += w0
    w3, d3 = _place(result, orig, 3, newA, free)
    writes += w3
    assert dec_at(comp(newA), 0)[0] == newA and dec_at(comp(bytes(font)), 0)[0] == bytes(font)
    return dict(lines=len(FR), writes=writes,
                font=dict(d0, new_offset=stream_off(0, result)), tilemap=dict(d3),
                intro_max=INTRO_LINE_MAX)


def apply_credits(orig, result, project, font_final=None):
    """Crédits de fin FR : efface la grille idx4 EN, écrit les lignes FR centrées (section projet
    « credits »), guillemets des rangs 0 et 3 ajoutés comme en EN. La police n'est PAS réécrite :
    les tuiles d'accents référencées doivent avoir été déposées par apply_intro (voir docstring).
    `font_final` = police telle qu'elle sera dans la ROM finale (pour la vérification d'accentuation)."""
    section = project.get('credits') or {}
    FR = {int(k): v for k, v in (section.get('lines') or {}).items()}
    if not FR:
        raise ValueError('Section credits sans lignes : rien à construire.')
    FR[0] = '\x06' + FR[0]
    FR[3] = FR[3] + '\x06'
    font, TOP, BOT, added = _font_for(orig, list(CREDITS_POOL), FR.values(), CREDITS_LINE_MAX, 'crédits', extra=('\x06',))
    if font_final is not None and added:
        empty = [repr(c) for c, t in added.items() if not any(font_final[t * 16:(t + 1) * 16])]
        if empty:
            raise ValueError('Crédits : tuiles d\'accentuation vides dans la police finale (%s) ; '
                             'appliquer la section intro ou étendre la police.' % ', '.join(empty))
    off4 = stream_off(4, orig)
    d4, _ = dec_at(orig, off4)
    nfull = len(d4) // 64 * 64
    tail = d4[nfull:]
    rows = [bytearray(d4[i:i + 64]) for i in range(0, nfull, 64)]
    blank = bytearray(b'\x00\x30' * 32)
    for r in range(len(rows)):
        if any(rows[r][i] for i in range(0, 64, 2)): rows[r] = bytearray(blank)
    for L, s in FR.items():
        if 2 * L + 1 >= len(rows):
            raise ValueError('crédits : rang %d hors grille.' % L)
        col = (32 - len(s)) // 2
        for k, ch in enumerate(s):
            t = GUIL if ch == '\x06' else TOP[ch]
            b = 0x00 if ch == '\x06' else BOT[ch]
            rows[2 * L][2 * (col + k)] = t
            rows[2 * L + 1][2 * (col + k)] = b
    new4 = b''.join(bytes(x) for x in rows) + tail
    assert len(new4) == len(d4)
    c4 = comp(new4)
    used4 = dec_at(orig, off4)[1]
    writes = []
    if len(c4) <= used4:
        result[off4:off4 + used4] = c4 + b'\xff' * (used4 - len(c4))
        writes.append((off4, used4))
        detail = dict(slot=off4, old_compressed=used4, compressed=len(c4), relocated=False)
    else:
        a = CREDITS_FREE
        if any(result[x] != 0xFF for x in range(a, a + len(c4))):
            raise ValueError('crédits : zone de relocalisation %#x occupée.' % a)
        result[a:a + len(c4)] = c4
        struct.pack_into('<H', result, TBL + 8, 0x8000 + (a - TBL))
        result[off4:off4 + used4] = b'\xff' * used4
        writes += [(a, len(c4)), (TBL + 8, 2), (off4, used4)]
        detail = dict(slot=off4, old_compressed=used4, compressed=len(c4), relocated=True, placed_at=a)
    assert dec_at(c4, 0)[0] == new4
    return dict(lines=len(FR), writes=writes, grid=detail, credits_max=CREDITS_LINE_MAX)


def apply_cinema(orig, result, project):
    """Apporte les deux patches cinéma dans l'ordre validé (intro puis crédits).
    Retourne le détail pour le rapport de build ; les zones écrites sont dans ['writes']."""
    detail = {}
    writes = []
    if project.get('intro'):
        intro = apply_intro(orig, result, project)
        intro['font']['final_offset'] = stream_off(0, result)
        detail['intro'] = intro
        writes += intro['writes']
    # Police telle qu'elle sera dans la ROM finale (le pointeur idx0 donne sa position,
    # sur place ou relocalisée) : sert à vérifier l'accentuation des crédits.
    font_final = bytearray(dec_at(result, stream_off(0, result))[0])
    if project.get('credits'):
        credits = apply_credits(orig, result, project, font_final=font_final)
        detail['credits'] = credits
        writes += credits['writes']
    if not detail:
        return None
    return dict(writes=writes, **detail)
