"""Panneau de statut (HUD) : libellés bitmap 8 px.

Le panneau est dessiné par le moteur à partir de trois ressources :

* DF8020  page de police 0 (2bpp) -> VRAM 0xD000 -> tuiles de carte 0x100..0x1FF
* DF89BE  page de police 1 (2bpp) -> VRAM 0xE000 -> tuiles de carte 0x200..0x2FF
* DF9BB2  modèle de l'interface (mots de 16 bits), lignes 31 à 36

Chaque libellé occupe une suite de cellules fixes ; les colonnes qui suivent
sont remplies par le moteur avec les valeurs numériques. Les libellés sont donc
peints à l'intérieur de leurs cellules, sans jamais déborder sur les valeurs.

Chaque libellé porte un deux-points final peint dans les deux derniers pixels
de sa dernière tuile (NIV:, ATTAQUE:, VITESSE:, GARDE AV:, CRITIQUE:,
GARDE AR:, ESQUIVE:), comme les cellules deux-points 0x148 de l'anglais ;
l'espacement
des mots est resserré juste assez pour que le texte et le deux-points tiennent.
Les libellés droits se terminent tous sur la colonne 13 (valeurs en 14), les
libellés gauches sur la colonne 5 : le tableau reste aligné.

Les tuiles 0x148 (deux-points partagé) et 0x50..0x59 (chiffres) ne sont jamais
modifiées. Le bit de priorité 0x2000 des mots de carte est conservé.
"""
import struct

from thg_lz import decompress
from thg_interface import PATTERNS

F0 = 0x2F8020
F1 = 0x2F89BE
MAP = 0x2F9BB2
F0_CAPACITY = 0x89BE - 0x8020
F1_CAPACITY = 0x941E - 0x89BE
MAP_CAPACITY = 0xA1E3 - 0x9BB2
PRIORITY = 0x2000

# (clé, identifiant, anglais, français proposé, page, ligne, colonnes, tuiles, japonais)
LABELS = (
    ('LV',       'H000.message', 'LV',       'NIV',     0, 31, (12, 13),           (0x101, 0x110),                                     'LV'),
    ('HP',       'H001.message', 'HP',       'PV',      0, 31, (20,),              (0x111,),                                           'HP'),
    ('SP',       'H002.message', 'SP',       'SP',      0, 32, (20,),              (0x13B,),                                           'SP'),
    ('ATTACK',   'H003.message', 'ATTACK',   'ATTAQUE:', 0, 34, (2, 3, 4, 5),      (0x13C, 0x13D, 0x149, 0x14A),                       'アタック'),
    ('SPEED',    'H004.message', 'SPEED',    'VITESSE', 0, 34, (10, 11, 12, 13),   (0x14B, 0x14C, 0x15C, 0x15D),                       'すばやさ'),
    ('FGUARD',   'H005.message', 'FGUARD',   'GARDE AV:', 0, 35, (2, 3, 4, 5),     (0x15E, 0x15F, 0x16A, 0x16B),                       'Fガード'),
    ('CRITICAL', 'H006.message', 'CRITICAL', 'CRITIQUE', 0, 35, (10, 11, 12, 13),  (0x16C, 0x16D, 0x16E, 0x16F),                       'つうれつ'),
    ('BGUARD',   'H007.message', 'BGUARD',   'GARDE AR:', 0, 36, (2, 3, 4, 5),     (0x17C, 0x17D, 0x17E, 0x17F),                       'Bガード'),
    ('EVADE',    'H008.message', 'EVADE',    'ESQUIVE', 0, 36, (10, 11, 12, 13),   (0x18C, 0x18E, 0x18F, 0x19C),                       'かいひ'),
    # 0x1A0 et 0x1B0 servent de tuiles « vierges » aux cartes d'autres écrans
    # (réglages) : le moteur les pose en remplissage ; les peindre créerait des
    # « E » fantômes. FAIBLE utilise donc 0x19D (vierge en anglais, non référencé).
    ('ELMT',     'H009.message', 'ELMT',     'FAIBLE',  0, 36, (17, 18, 19),       (0x19E, 0x19F, 0x19D),                              '弱点'),
)

BY_ID = {label[1]: label for label in LABELS}
LETTERS = frozenset('ABCDEFGHIJKLMNOPQRSTUVWXYZ :')

# Deux-points de deux pixels avec ombre basse, placé dans la dernière tuile.
COLON = (
    (0, 1, 3), (1, 1, 3),
    (0, 2, 3), (1, 2, 3),
    (0, 3, 2), (1, 3, 2),
    (0, 4, 3), (1, 4, 3),
    (0, 5, 3), (1, 5, 3),
    (0, 6, 2), (1, 6, 2),
)


def _prefix(text, word_gap):
    points = {}
    cursor = 0
    for char in text:
        if char == ' ':
            cursor += word_gap
            continue
        pattern = PATTERNS[char]
        width = len(pattern[0])
        for y in range(7):
            for x in range(width):
                if pattern[y][x] == '1':
                    points[(cursor + x, y)] = 3
                    if cursor + x - 1 >= 0:
                        points.setdefault((cursor + x - 1, y), 2)
                    if y + 1 < 8:
                        points.setdefault((cursor + x, y + 1), 2)
        cursor += width + 1
    return cursor, points


def _layout(text, maximum=None):
    """Retourne (largeur, pixels colorés).

    Un deux-points final est placé dans les deux derniers pixels de la cellule
    quand ``maximum`` est connu ; l'espacement des mots est alors resserré juste
    assez pour que le libellé et le deux-points tiennent.
    """
    if ':' in text and (text.count(':') != 1 or not text.endswith(':')):
        raise ValueError('Panneau de statut : le deux-points doit être unique et final.')
    colon = text.endswith(':')
    prefix = text[:-1] if colon else text
    if not colon:
        return _prefix(prefix, 3)
    for word_gap in (3, 2, 1, 0):
        cursor, points = _prefix(prefix, word_gap)
        position = maximum - 2 if maximum is not None else cursor + 1
        if cursor <= position:
            for dx, dy, colour in COLON:
                points[(position + dx, dy)] = colour
            return position + 2, points
    raise ValueError(f'{text!r} : le libellé et son deux-points dépassent {maximum} pixels.')


def _paint(font, text, tiles, page):
    maximum = len(tiles) * 8
    width, pixels = _layout(text, maximum)
    if width > maximum:
        raise ValueError(f'{text!r} : {width} pixels pour un maximum de {maximum}.')
    base = 0x100 if page == 0 else 0x200
    for y in range(8):
        for x in range(maximum):
            address = (tiles[x // 8] - base) * 16 + (y % 8) * 2
            mask = 128 >> (x % 8)
            # Le fond des libellés est en index 1 (couleur du panneau), pas en
            # index 0 : le moteur ne recolorise 0->1 que les tuiles qu'il gère
            # (0x102..0x10F, 0x120..0x1FF) et laisse 0x101/0x110..0x11F telles
            # quelles ; un fond index 0 y rendrait un carré noir (bug du «NIV»
            # après traduction, la tuile 0x110 du «V» n'étant pas corrigée).
            color = pixels.get((x, y), 1)
            for bit in (0, 1):
                font[address + bit] = (font[address + bit] & (255 ^ mask)) | (mask if color & (1 << bit) else 0)
    return width


def maximum(identifier):
    return len(BY_ID[identifier][6]) * 8


def validate_text(identifier, text):
    if identifier not in BY_ID:
        raise ValueError('Libellé de HUD inconnu.')
    normalized = text.upper()
    if normalized != text:
        raise ValueError('Panneau de statut : affichage en capitales, saisir le texte en capitales.')
    unknown = sorted(set(text) - LETTERS)
    if unknown:
        raise ValueError('Panneau de statut : lettres A-Z, espaces et deux-points seulement, sans accents (8 px).')
    width, _ = _layout(text, maximum(identifier))
    if width > maximum(identifier):
        raise ValueError(f'Panneau de statut : {width} pixels pour un maximum de {maximum(identifier)}.')
    return text.encode('utf-8'), [width]


def entries(rom, jp=None):
    f0 = decompress(rom, F0)[0]
    result = []
    for index, (key, identifier, english, french, page, row, columns, tiles, japanese) in enumerate(LABELS):
        first = tiles[0] - (0x100 if page == 0 else 0x200)
        note = (f'Panneau de statut ligne {row}, colonnes {list(columns)} ; '
                f'{len(columns) * 8} pixels maximum, capitales sans accents (8 px). '
                'Les valeurs numériques restent dans les colonnes suivantes.')
        if key == 'SP':
            note += (' SP est la ressource propre au jeu (pouvoir spécial, pas des points de magie) ; '
                     'le japonais et les dialogues français gardent SP.')
        if key == 'ELMT':
            note += (' 弱点 = faiblesse ; la ligne montre les quatre types 火/氷/雷/物. '
                     'FAIBLE tient en 21 px sur 24 ; accent impossible en 8 px.')
        if key in ('FGUARD', 'BGUARD'):
            note += (' Fガード = défense de face ; Bガード = défense du dos et des côtés.')
        if key in ('ATTACK', 'FGUARD', 'BGUARD'):
            note += (' Deux-points final possible dans les deux derniers pixels de la dernière '
                     'tuile ; l\'espacement des mots est resserré au besoin.')
        alignment = 'none'
        if jp is not None:
            alignment = 'manual_reference'
            note += (' Japonais de référence pour le sens : le panneau JP décale parfois '
                     'la colonne de départ, ne pas aligner les indices de police EN/JP.')
        result.append(dict(
            id=identifier, family='hud_status', category='hud', kind='message',
            record_id=index, game_id=None, pointer_offset=None,
            offset=F0, length=16,
            raw_hex=f0[first * 16:(first + 1) * 16].hex(),
            english=english, japanese=japanese if jp is not None else '',
            jp_raw_hex='', jp_alignment=alignment,
            references=[],
            controls=[],
            confidence='observed', build_support='bitmap_hud', active=True,
            french='', status='todo', note=note))
    return result


def apply(f0, f1, tilemap, rows):
    """Peint les libellés français modifiés dans les tampons décompressés.

    Un libellé est peint dès qu'il a un texte français, même identique à
    l'anglais : la tuile harmonisée peut différer de la cellule de base
    (SP = 'SP' utilise la tuile 0x13B alors que la cellule anglaise vaut
    0x7F). Peindre est idempotent ; un champ vide (garde de régression
    alpha30) n'est jamais peint.
    """
    by_id = {row['id']: row for row in rows}
    font0 = bytearray(f0)
    font1 = bytearray(f1)
    map_bytes = bytearray(tilemap)
    for key, identifier, english, french, page, row, columns, tiles, japanese in LABELS:
        row_data = by_id.get(identifier)
        text = (row_data or {}).get('french') or ''
        if not text:
            continue
        font = font0 if page == 0 else font1
        _paint(font, text, tiles, page)
        for column, tile in zip(columns, tiles):
            struct.pack_into('<H', map_bytes, row * 64 + column * 2, PRIORITY | tile)
        if key == 'CRITICAL':
            # CRITIQUE: occupe les colonnes 10 à 13 (aligné sur les deux-points
            # peints des autres libellés droits) ; la cellule anglaise de la
            # colonne 9, hors span, est effacée pour éviter un glyphe fantôme.
            struct.pack_into('<H', map_bytes, row * 64 + 9 * 2, 0x210F)
    return font0, font1, map_bytes
