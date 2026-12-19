"""Editable text in the native compressed save/load tilemap.

This font has two tiles per glyph. It is independent of the dialog font;
accented dialog glyphs must never be written into these tilemaps.
"""
import struct
from thg_lz import decompress, compress_optimal

RESOURCE = 0x25EC28
COMPRESSED_SIZE = 1490
DECODED_SIZE = 7314
# id, bottom row, width, blank tile, source text, description, observed
FIELDS = (
    ('G000.message', 0x1BD2, 13, 0x2200, 'Choose a Game', 'Titre du chargement', False),
    ('G001.message', 0x1C52, 13, 0x2200, 'Choose a Spot', 'Titre de la sauvegarde', True),
    ('G002.message', 0x18E6, 11, 0x0193, 'Now Saving!', 'Sauvegarde en cours', True),
    ('G003.message', 0x0EDA, 7, 0x0200, 'No Data', 'Emplacement de sauvegarde vide', True),
    ('G004.message', (0x1884, 0x1906), (7, 5), 0x0193, 'Are you\nsure?', 'Confirmation de sauvegarde', True),
    ('G005.message', 0x1898, 3, 0x0193, 'Yes', 'Confirmation : choix Oui', True),
    ('G006.message', 0x1918, 3, 0x0193, 'No', 'Confirmation : choix Non', True),
)


def positions(field):
    """One or more independently positioned rows of a logical text field."""
    bottom, width = field[1:3]
    return tuple(zip(bottom, width)) if isinstance(bottom, tuple) else ((bottom, width),)


def glyph(ch, blank):
    if ch == ' ':
        return blank
    flags = 0 if blank == 0x0200 else 0x2000
    symbols = {str(i): 0x290 + i for i in range(10)}
    symbols.update({'?': 0x29A, '!': 0x29B, "'": 0x315, '.': 0x316,
                    ',': 0x317, '&': 0x318, '-': 0x31A, ':': 0x31B})
    if ch in symbols:
        return flags + symbols[ch]
    if not ('A' <= ch <= 'Z' or 'a' <= ch <= 'z'):
        raise ValueError("Police de sauvegarde : lettres A–Z/a–z, chiffres, espaces et ! ? ' . , & - : uniquement ; accents indisponibles.")
    index = ord(ch) - (ord('A') if ch.isupper() else ord('a') - 26)
    slot = index + 1
    return flags + 0x02B0 + (slot // 16) * 32 + slot % 16


def validate_text(identifier, text):
    field = next((f for f in FIELDS if f[0] == identifier), None)
    if field is None:
        raise ValueError('Champ graphique inconnu.')
    spans = positions(field)
    lines = text.split('\n')
    if len(lines) > len(spans):
        raise ValueError(f'{identifier} : maximum {len(spans)} ligne(s) dans cette zone graphique.')
    for line, (_, width) in zip(lines, spans):
        if len(line) > width:
            raise ValueError(f'{identifier} : maximum {width} caractères sur cette ligne graphique.')
        for ch in line:
            glyph(ch, field[3])
    return text.encode('ascii'), [len(line) * 8 for line in lines]


def source_map(rom):
    data, consumed = decompress(rom, RESOURCE)
    if consumed != COMPRESSED_SIZE or len(data) != DECODED_SIZE:
        raise ValueError('Ressource graphique de sauvegarde incompatible.')
    for field in FIELDS:
        blank, source = field[3:5]
        for (bottom, width), line in zip(positions(field), source.split('\n')):
            for i, ch in enumerate(line.ljust(width)):
                word = glyph(ch, blank)
                top = word if ch == ' ' else word - 16
                if struct.unpack_from('<H', data, bottom + i * 2)[0] != word or struct.unpack_from('<H', data, bottom - 64 + i * 2)[0] != top:
                    raise ValueError('Tuiles source de sauvegarde incompatibles.')
    return data


def entries(rom):
    source_map(rom)
    raw = rom[RESOURCE:RESOURCE + COMPRESSED_SIZE].hex()
    return [dict(id=identifier, family='menu_graphics', category='menus', kind='message',
                 record_id=index, game_id=None, pointer_offset=None, offset=RESOURCE,
                 length=COMPRESSED_SIZE, raw_hex=raw, english=source, subject=subject,
                 japanese='', jp_raw_hex='', jp_alignment='none', references=[], controls=[],
                 confidence='observed' if observed else 'resource_structure',
                 build_support='compressed_tilemap', active=True, french='', status='todo',
                 note=f'Texte graphique : {width} caractères maximum par ligne, sans accents. Deux tuiles par lettre ; ressource recompressée sans déplacement. Police visuellement en capitales. La confirmation conserve ses deux lignes distinctes.')
            for index, (identifier, _, width, _, source, subject, observed) in enumerate(FIELDS)]


def build(rom, selected):
    data = bytearray(source_map(rom))
    by_id = {row['id']: row for row in selected}
    for field in FIELDS:
        identifier, _, _, blank, _, _, _ = field
        if identifier not in by_id:
            continue
        text = by_id[identifier]['french']
        validate_text(identifier, text)
        lines = text.split('\n')
        for line_index, (bottom, width) in enumerate(positions(field)):
            line = lines[line_index] if line_index < len(lines) else ''
            for i, ch in enumerate(line.ljust(width)):
                word = glyph(ch, blank)
                struct.pack_into('<H', data, bottom + i * 2, word)
                struct.pack_into('<H', data, bottom - 64 + i * 2, word if ch == ' ' else word - 16)
    packed = compress_optimal(data)
    if len(packed) > COMPRESSED_SIZE:
        raise ValueError(f'Textes graphiques de sauvegarde : {len(packed)} octets compressés, maximum {COMPRESSED_SIZE}. Raccourcir ou reformuler les textes.')
    if decompress(packed)[0] != data:
        raise ValueError('Échec de vérification de la recompression graphique.')
    return packed.ljust(COMPRESSED_SIZE, b'\x00'), len(packed)
