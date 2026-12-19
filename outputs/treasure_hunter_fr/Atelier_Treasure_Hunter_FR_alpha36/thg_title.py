"""Editable title choices inside the native compressed sprite bitmap.

The two labels share16x16 sprites. Wide French text extends the native
descriptor from four to six blocks; cursor, logos and credits stay separate.
"""
import struct
from functools import lru_cache
import thg_places
import thg_credits
from thg_lz import decompress, compress_optimal

RESOURCE = 0x2FBC55
COMPRESSED_SIZE = 4611
DECODED_SIZE = 8264
MAX_WIDTH = 96
DESCRIPTOR = 0x2888D
POINTER_LOW = 0x2881F
POINTER_HIGH = 0x28824
FIELDS = (
    ('T000.message', 6, 'NEW GAME', 'Écran titre : nouvelle partie'),
    ('T001.message', 7, 'CONTINUE', 'Écran titre : continuer la partie'),
)
CREDIT_FIELDS = (
    ('T002.message', 0, thg_credits.SOURCE_TEXT, 'Petits crédits : première ligne'),
    ('T003.message', 1, 'METALHAWK: obsolete', 'Petits crédits : seconde ligne'),
)


def source_map(rom):
    if struct.unpack_from('<H', rom, 0x2F800E)[0] != 0xBC55:
        raise ValueError('Pointeur graphique du titre incompatible.')
    data, consumed = decompress(rom, RESOURCE)
    if consumed != COMPRESSED_SIZE or len(data) != DECODED_SIZE:
        raise ValueError('Ressource graphique du titre incompatible.')
    return data


@lru_cache(maxsize=1)
def font_data(rom):
    # Build in memory; title text does not depend on translating place labels.
    return decompress(thg_places.build_font(rom))[0]


def layout(rom, text):
    if '\n' in text or any(ch not in thg_places.ALPHABET for ch in text):
        raise ValueError('Titre : une ligne de lettres françaises, espaces ou ponctuation simple.')
    font = font_data(rom)
    pixels = set()
    cursor = 0
    for ch in text:
        if ch == ' ':
            cursor += 8
            continue
        tile = thg_places.tile_word(ch) & 1023
        points = []
        for y in range(8):
            for x in range(8):
                value = sum(((font[tile*32+(bit//2)*16+y*2+bit%2] >> (7-x)) & 1) << bit for bit in range(4))
                if value:
                    points.append((x, y))
        if not points:
            raise ValueError('Glyphe vide dans la police du titre.')
        left = min(x for x, _ in points)
        right = max(x for x, _ in points)
        pixels.update((cursor + x - left, y) for x, y in points)
        cursor += right - left + 2
    if cursor > MAX_WIDTH:
        raise ValueError(f'Titre : {cursor} pixels, maximum{MAX_WIDTH}. Raccourcir le libellé.')
    return pixels, cursor


def validate_text(identifier, text, rom):
    if identifier in {field[0] for field in CREDIT_FIELDS}:
        _, width = thg_credits.layout(rom,text)
        return text.encode('utf-8'),[width]
    if identifier not in {field[0] for field in FIELDS}:
        raise ValueError('Libellé de titre inconnu.')
    _, width = layout(rom, text)
    return text.encode('utf-8'), [width]


def entries(rom):
    source_map(rom)
    raw = rom[RESOURCE:RESOURCE + COMPRESSED_SIZE].hex()
    return [dict(id=identifier, family='title_graphics', category='menus', kind='message',
                 record_id=index, game_id=None, pointer_offset=None, offset=RESOURCE,
                 length=COMPRESSED_SIZE, raw_hex=raw, english=english, subject=subject,
                 japanese='', jp_raw_hex='', jp_alignment='none', references=[], controls=[],
                 confidence='observed', build_support='compressed_title', active=True,
                 french='', status='todo',
                 note=('Petits crédits centrés : maximum96 pixels, style de la ligne THG English Release repris. Les deux lignes utilisent cette même petite police.' if identifier in {'T002.message','T003.message'} else 'Libellé en pixels : une ligne de96 pixels maximum, accents français admis. Les deux choix partagent la même police.'))
            for index, (identifier, _, english, subject) in enumerate(FIELDS+CREDIT_FIELDS)]


def set_pixel(data, row, x, y, value, column_start=2):
    tile = row * 16 + column_start + x // 8
    start = 0x1000 + tile * 32
    mask = 1 << (7 - x % 8)
    for bit in range(4):
        address = start + (bit // 2) * 16 + y * 2 + bit % 2
        data[address] = (data[address] & (255 ^ mask)) | (mask if value & (1 << bit) else 0)


def extended_descriptor(rom):
    original = b''.join(struct.pack('<BhhH', 0, -8, x, tile)
                        for x, tile in zip((-32, -16, 0, 16), (0x3062, 0x3064, 0x3066, 0x3068))) + b'\xff'
    if rom[DESCRIPTOR:DESCRIPTOR + len(original)] != original:
        raise ValueError('Liste native des sprites du titre incompatible.')
    if rom[POINTER_LOW - 1:POINTER_HIGH + 1] != bytes.fromhex('a98d9dee09a988') or rom[0x28828:0x2882D] != bytes.fromhex('a9859d380a'):
        raise ValueError('Chargement du pointeur des sprites incompatible.')
    data = source_map(rom)
    for row in (6, 7):
        start = 0x1000 + (row * 16 + 10) * 32
        if any(data[start:start + 4 * 32]):
            raise ValueError('Les tuiles d’extension du titre sont déjà occupées.')
    return original[:-1] + struct.pack('<BhhH', 0, -8, 32, 0x306A) + struct.pack('<BhhH', 0, -8, 48, 0x306C) + b'\xff'


def needs_extension(rom, selected):
    return any(layout(rom, row['french'])[1] > 64 for row in selected if row['id'] in {f[0] for f in FIELDS})


def build(rom, selected):
    data = bytearray(source_map(rom))
    by_id = {row['id']: row for row in selected}
    for identifier, row, english, _ in (FIELDS if any(f[0] in by_id for f in FIELDS) else ()):
        text = by_id[identifier]['french'] if identifier in by_id else english
        points, _ = layout(rom, text)
        for y in range(8):
            for x in range(MAX_WIDTH):
                set_pixel(data, row, x, y, 0)
        # Palette0 OBJ: native color1 is white, color15 a dark red shadow.
        for x, y in points:
            if x + 1 < MAX_WIDTH and y + 1 < 8:
                set_pixel(data, row, x + 1, y + 1, 15)
        for x, y in points:
            set_pixel(data, row, x, y, 1)
    if any(field[0] in by_id for field in CREDIT_FIELDS):
        for identifier,row,english,_ in CREDIT_FIELDS:
            text=by_id[identifier]['french'] if identifier in by_id else english
            points,width=thg_credits.layout(rom,text);left=(96-width)//2
            for y in range(8):
                for x in range(96):set_pixel(data,row,x,y,0,column_start=0)
            for x,y in points:set_pixel(data,row,x+left,y,1,column_start=0)
    packed = compress_optimal(data)
    if len(packed) > COMPRESSED_SIZE:
        raise ValueError(f'Titre : {len(packed)} octets compressés, maximum{COMPRESSED_SIZE}. Reformuler les libellés.')
    if decompress(packed)[0] != data:
        raise ValueError('Échec de vérification du titre recompressé.')
    return packed.ljust(COMPRESSED_SIZE, b'\x00'), len(packed)
