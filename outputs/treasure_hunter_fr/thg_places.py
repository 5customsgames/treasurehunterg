"""Save/load location labels, distinct from event-script place names.

Native resource table AC:8000 index9 selects AC:B63E. The decompressed
map contains32 slots of16 tile words (8 columns,2 rows);28 are populated.
English uses8px letters; Japanese uses paired8px halves of16px glyphs.
"""
import struct
from thg_codec import GLYPHS, REVERSE
from thg_lz import decompress, compress_optimal

RESOURCE = 0x16363E
POINTER = 0x160012
SOURCE_SIZE = 449
FONT_RESOURCE = 0x162FD9
FONT_POINTER = 0x160010
ACCENTS = 'éèêëàâäîïôöùûüçœÉÈÊËÀÂÄÎÏÔÖÙÛÜÇŒ'
EXTRA_TILES = {ch: 0x95 + i for i, ch in enumerate(ACCENTS + '.,-')}
JAPANESE = (
    'イラートの洞窟', 'セビアの町', 'イラートの森', 'タニアの町',
    'ゴルゴビナ', 'アブノバ山麓西', '魔人の塔', 'アブノバ山途中',
    'ヘルマンの洞窟', '猫ばばの城', 'コロポックル島', 'アクラス港',
    'バベルの塔', 'ハロー地下道', 'ピラミッドの村', '小ピラミッド',
    '大ピラミッド', 'ラヴィの町', 'ウノイの町', 'レクルの町',
    '地下都市', 'アトランティス', '記録マシーン', '世界樹の国',
    '世界樹の城', 'ファルアの学校', 'ダハラの森', 'アロシュ城',
)
ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz\'.,- ' + ACCENTS


def tile_word(ch):
    if ch == ' ':
        return 0x2000
    return 0x2000 + (EXTRA_TILES[ch] if ch in EXTRA_TILES else REVERSE[ch] + 0x4E)


def build_font(rom):
    """Use empty native small-font tiles, preserving all existing glyphs."""
    if struct.unpack_from('<H', rom, FONT_POINTER)[0] != 0xAFD9:
        raise ValueError('Pointeur de petite police incompatible.')
    data, consumed = decompress(rom, FONT_RESOURCE)
    if len(data) != 8276 or consumed != 634:
        raise ValueError('Petite police source incompatible.')
    data = bytearray(data)
    if any(data[0x95 * 32:0xB8 * 32]):
        raise ValueError('Les cases de police française sont déjà occupées.')
    def rows(ch):
        start = (REVERSE[ch] + 0x4E) * 32
        return [data[start + y * 2] for y in range(8)]
    bases = dict(zip('éèêëàâäîïôöùûüç', 'eeeeaaaiioouuuc'))
    for ch, tile in EXTRA_TILES.items():
        lower = ch.lower()
        if ch == '.':
            bitmap = [0, 0, 0, 0, 0, 0, 0x18, 0]
        elif ch == ',':
            bitmap = [0, 0, 0, 0, 0, 0, 0x18, 0x10]
        elif ch == '-':
            bitmap = [0, 0, 0, 0, 0x7E, 0, 0, 0]
        elif lower == 'œ':
            bitmap = [0, 0, 0x76, 0x99, 0x9F, 0x90, 0x76, 0]
        else:
            bitmap = rows(bases[lower])
            if any(bitmap[:2]) or bitmap[7]:
                raise ValueError('La petite lettre source ne laisse pas de place à un accent.')
            if lower == 'ç':
                bitmap[7] = 0x10
            elif lower in 'é':
                bitmap[:2] = [0x08, 0x10]
            elif lower in 'èàù':
                bitmap[:2] = [0x20, 0x10]
            elif lower in 'êâîôû':
                bitmap[:2] = [0x10, 0x28]
            elif lower in 'ëäïöü':
                bitmap[:2] = [0x28, 0]
        # Existing letters use color3 in the same four-plane palette.
        glyph = bytearray(32)
        for y, value in enumerate(bitmap):
            glyph[y * 2:y * 2 + 2] = bytes((value, value))
        data[tile * 32:(tile + 1) * 32] = glyph
    packed = compress_optimal(data)
    if decompress(packed)[0] != data:
        raise ValueError('Échec de vérification de la petite police recompressée.')
    return packed


def source_map(rom):
    if struct.unpack_from('<H', rom, POINTER)[0] != 0xB63E:
        raise ValueError('Pointeur source des lieux de sauvegarde incompatible.')
    data, consumed = decompress(rom, RESOURCE)
    if consumed != SOURCE_SIZE or len(data) != 1025 or data[896:] != bytes(129):
        raise ValueError('Ressource source des lieux de sauvegarde incompatible.')
    return data


def source_text(data, index):
    words = struct.unpack_from('<16H', data, index * 32)
    chars = []
    extra = {tile: ch for ch, tile in EXTRA_TILES.items()}
    for word in words:
        if word == 0x2000:
            chars.append(' ')
        elif word - 0x2000 in extra:
            chars.append(extra[word - 0x2000])
        else:
            code = word - 0x2000 - 0x4E
            if code not in GLYPHS or GLYPHS[code] not in ALPHABET:
                raise ValueError('Glyphe inconnu dans un lieu de sauvegarde.')
            chars.append(GLYPHS[code])
    return ''.join(chars[:8]).rstrip() + '\n' + ''.join(chars[8:]).rstrip()


def validate_text(identifier, text):
    if identifier not in {f'P{i:03d}.name' for i in range(28)}:
        raise ValueError('Lieu de sauvegarde inconnu.')
    lines = text.split('\n')
    if len(lines) > 2 or any(len(line) > 8 for line in lines):
        raise ValueError(f'{identifier} : deux lignes de huit caractères maximum.')
    if any(ch not in ALPHABET for line in lines for ch in line):
        raise ValueError('Police des lieux de sauvegarde : lettres françaises, espaces, apostrophe droite, point, virgule et tiret uniquement.')
    return text.encode('utf-8'), [len(line) * 8 for line in lines]


def entries(rom, jp=None):
    data = source_map(rom)
    japanese = None
    if jp is not None:
        if struct.unpack_from('<H', jp, POINTER)[0] != 0xB63E:
            raise ValueError('Pointeur japonais des lieux incompatible.')
        japanese, consumed = decompress(jp, RESOURCE)
        if len(japanese) != 1024 or consumed != 615:
            raise ValueError('Ressource japonaise des lieux incompatible.')
    raw = rom[RESOURCE:RESOURCE + SOURCE_SIZE].hex()
    return [dict(id=f'P{i:03d}.name', family='place_labels', category='places', kind='name',
                 record_id=i, game_id=i, pointer_offset=POINTER, offset=RESOURCE,
                 length=SOURCE_SIZE, raw_hex=raw, english=source_text(data, i),
                 subject='Lieu dans les sauvegardes', japanese=JAPANESE[i] if jp is not None else '',
                 jp_raw_hex=japanese[i*32:(i+1)*32].hex() if japanese is not None else '',
                 jp_alignment='tilemap_index' if japanese is not None else 'none',
                 references=[], controls=[], active=True, build_support='compressed_places',
                 confidence='observed' if i == 0 else 'resource_structure',
                 french='', status='todo',
                 note='Libellé graphique de sauvegarde : deux lignes de huit caractères, accents français et ponctuation ajoutés à la petite police. Nom complet français dans le glossaire. Référence japonaise lue dans les tuiles de la même table ; ce champ ne renomme pas les dialogues.')
            for i in range(28)]


def build(rom, selected):
    data = bytearray(source_map(rom))
    for row in selected:
        validate_text(row['id'], row['french'])
        index = int(row['id'][1:4])
        lines = row['french'].split('\n')
        text = lines[0].ljust(8) + (lines[1] if len(lines) == 2 else '').ljust(8)
        words = [tile_word(ch) for ch in text]
        struct.pack_into('<16H', data, index * 32, *words)
    packed = compress_optimal(data)
    if decompress(packed)[0] != data:
        raise ValueError('Échec de vérification des lieux recompressés.')
    return packed
