"""Menu bitmap labels, settings stream and shared controller references.

DF89BE is a4096-byte2bpp font. DF9BB2 holds the menu templates.
The original Japanese streams occupy the whole2656/1585-byte allocations,
ending exactly at the following resource pointers. English shortened them.
"""
import struct
from thg_lz import decompress, compress_optimal

FONT = 0x2F89BE
MAP = 0x2F9BB2
FONT_CAPACITY = 2656
MAP_CAPACITY = 1585
# id, English, original columns, new columns, template offsets, description
FIELDS = (
    ('U000.message', 'ITEM', (0x20, 0x21), (0x20, 0x21, 0x22), (0x144, 0x444), 'Objets : menu et en-tête d’inventaire'),
    ('U001.message', 'TECHNIQUE', (0x23, 0x24, 0x25, 0x26), (0x23, 0x24, 0x25, 0x26), (0x4C4,), 'Commande des talents'),
    ('U002.message', 'CONFIG', (0x28, 0x29, 0x2A), (0x28, 0x29, 0x2A), (0x544,), 'Commande des réglages'),
    ('U003.message', 'EXIT', (0x2C, 0x2D), (0x2B, 0x2C, 0x2D, 0x27), (0x5C4,), 'Quitter le menu'),
    ('U004.message', 'CURSOR', (0xC0,0xC1,0xC2), (0xC0,0xC1,0xC2,0x4F), (), 'Curseur des réglages'),
    ('U005.message', 'BATTLE', (0xCD,0xCE,0xCF), (0xCD,0xCE,0xCF), (), 'Contexte du curseur : combat'),
    ('U006.message', 'MENU', (0xA4,0xA5,0xA6), (0xA4,0xA5,0xA6), (), 'Contexte du curseur : menus'),
    ('U007.message', 'RESET', (0x4C,0x4D,0x4E), (0x4C,0x4D,0x4E), (), 'Replacer le curseur au début'),
    ('U008.message', 'SAVE', (0x8E,0x8F), (0xA0,0xA1,0xA2,0xA3), (), 'Mémoriser la position du curseur'),
    ('U009.message', 'BUTTONS', (0x44,0x45,0x46,0x47), (0x44,0x45,0x46,0x47), (), 'Touches : les 24 premiers pixels servent aussi au singulier'),
    ('U010.message', 'DEFAULT', (0x8B,0x8C,0x8D), (0x8B,0x8C,0x8D), (), 'Commandes de base'),
    ('U011.message', 'CUSTOM', (0x6D,0x6E,0x6F), (0x6D,0x6E,0x6F), (), 'Commandes personnalisées'),
    ('U012.message', 'SOUND', (0xAB,0xAC,0xAD), (0xAB,0xAC,0xAD), (), 'Réglage du son'),
    ('U013.message', 'STEREO', (0x60,0x61,0x62,0x63), (0x60,0x61,0x62,0x63), (), 'Son stéréo'),
    ('U014.message', 'MONO', (0x65,0x66,0x67), (0x65,0x66,0x67), (), 'Son monophonique'),
    ('U015.message', 'SELECT', (0x48,0x49,0x4A), (0x48,0x49,0x4A,0x4B), (), 'Valider : action des touches X et A'),
    ('U016.message', 'HIT', (0xAE,0xAF), (0xAE,0xAF,0x84,0x87), (), 'Attaquer : action de la touche A'),
    ('U017.message', 'DASH', (0x2E,0x2F), (0x2E,0x2F,0x68), (), 'Courir : action de la touche B'),
    ('U018.message', 'CANCEL', (0x69,0x6A,0x6B), (0x69,0x6A,0x6B,0x6C), (), 'Annuler : action de la touche B'),
    ('U019.message', 'SAVE', (0x8E,0x8F), (0x8E,0x8F,0x8A,0xE0), (), 'Terminer la personnalisation des touches'),
    ('U020.message', 'ALLIES', (0xC3,0xC4,0xC5), (0xC3,0xC4,0xC5), (0x244,), 'Combat : liste des alliés'),
    ('U021.message', 'STATS', (0xC6,0xC7,0xC8), (0x0C,0xC7,0xC8,0x09), (0x2C4,), 'Combat : examiner une unité'),
    ('U022.message', 'END TURN', (0xC9,0xCA,0xCB,0xCC), (0xC9,0xCA,0xCB,0xCC), (0x344,), 'Combat : terminer le tour du personnage actif'),
)
PATTERNS = {
    'A': ('111','101','101','111','101','101','101'),
    'B': ('110','101','101','110','101','101','110'),
    'C': ('111','100','100','100','100','100','111'),
    'D': ('110','101','101','101','101','101','110'),
    'E': ('111','100','100','111','100','100','111'),
    'F': ('111','100','100','111','100','100','100'),
    'G': ('111','100','100','101','101','101','111'),
    'H': ('101','101','101','111','101','101','101'),
    'I': ('1',)*7,
    'J': ('01','01','01','01','01','11','11'),
    'K': ('101','101','110','100','110','101','101'),
    'L': ('10','10','10','10','10','10','11'),
    'M': ('11111','10101','10101','10101','10101','10101','10101'),
    'N': ('111','101','101','101','101','101','101'),
    'O': ('111','101','101','101','101','101','111'),
    'P': ('110','101','101','110','100','100','100'),
    'Q': ('111','101','101','101','101','101','111'),
    'R': ('110','101','101','110','101','101','101'),
    'S': ('111','100','100','111','001','001','111'),
    'T': ('111','010','010','010','010','010','010'),
    'U': ('101','101','101','101','101','101','111'),
    'V': ('101','101','101','101','101','101','010'),
    'W': ('10101','10101','10101','10101','10101','10101','11111'),
    'X': ('101','101','101','010','101','101','101'),
    'Y': ('101','101','101','010','010','010','010'),
    'Z': ('111','001','001','010','100','100','111'),
    'Œ': ('11111','10100','10100','10110','10100','10100','11111'),
}
ACCENT_BASE = dict(zip('ÉÈÊËÀÂÄÎÏÔÖÙÛÜÇ', 'EEEEAAA IIOOUUUC'.replace(' ', '')))


def glyph(ch, compact=False):
    upper = ch.upper()
    base = ACCENT_BASE.get(upper, upper)
    if base not in PATTERNS:
        raise ValueError('Interface : lettres françaises et espaces uniquement ; affichage en capitales.')
    pattern = ('101','111','111','101','101','101','101') if compact and base == 'M' else PATTERNS[base]
    width = max(len(pattern[0]), 3 if upper in ACCENT_BASE else 0)
    shift = (width - len(pattern[0])) // 2
    rows = [pattern[i] for i in (0,1,1,2,2,3,4,4,5,5,6)]
    points = {(x+shift, y+3) for y, row in enumerate(rows) for x, bit in enumerate(row) if bit == '1'}
    center = width // 2
    if upper == 'É':
        points.update(((center+1, 0), (center, 1)))
    elif upper in 'ÈÀÙ':
        points.update(((center-1, 0), (center, 1)))
    elif upper in 'ÊÂÎÔÛ':
        points.update(((center, 0), (center-1, 1), (center+1, 1)))
    elif upper in 'ËÄÏÖÜ':
        points.update(((center-1, 0), (center+1, 0)))
    elif upper == 'Ç':
        points.update(((center, 14), (center-1, 15)))
    if base == 'Q':
        points.add((width-1, 14))
    return width, points


def layout(text, compact=False):
    # Le curseur démarre toujours à la colonne 1 : la colonne d'ombre gauche du
    # premier glyphe est ainsi peinte (comme la police native, par exemple la
    # tuile 0xC0 dont la colonne 0 est à l'index 2). En mode compact le départ
    # à 0 élaguait cette première colonne de contour (bug réglages alpha34+).
    # La largeur retournée est l'étendue réelle des pixels (le dernier écart
    # inter-lettres n'est pas compté) : les mots pleine largeur (COMBAT,
    # COURSE) gardent alors leurs deux bords, l'ombre droite étant élaguée
    # comme chez le natif (dernière tuile 0xCF sans colonne d'ombre droite).
    points = set()
    cursor = 1
    for ch in text:
        if ch == ' ':
            cursor += 3
            continue
        width, shape = glyph(ch, compact)
        points.update((cursor+x, y) for x, y in shape)
        cursor += width + 1
    return cursor - 1, points


def validate_text(identifier, text):
    field = next((f for f in FIELDS if f[0] == identifier), None)
    if field is None:
        raise ValueError('Libellé d’interface inconnu.')
    if text == field[1]:
        return text.encode('utf-8'), [len(field[2])*8]
    width, _ = layout(text, identifier in COMPACT_IDS)
    maximum = len(field[3])*8
    if width > maximum:
        raise ValueError(f'Interface : {width} pixels, maximum{maximum} pour ce libellé.')
    return text.encode('utf-8'), [width]


def source_resources(rom):
    pointers = tuple(struct.unpack_from('<H', rom, 0x2F8000+i*2)[0] for i in range(5))
    if pointers[1:5] != (0x89BE,0x941E,0x9BB2,0xA1E3):
        raise ValueError('Allocations des ressources d’interface incompatibles.')
    font, fn = decompress(rom, FONT)
    tilemap, mn = decompress(rom, MAP)
    if (len(font),fn,len(tilemap),mn) != (4096,1979,4080,1540):
        raise ValueError('Ressources d’interface source incompatibles.')
    for tile in (0x09,0x19,0x0C,0x1C,0x22,0x27,0x2B,0x32,0x37,0x3B,0x4F,0x5F,0x64,0x74,0x4B,0x5B,0x84,0x94,0x87,0x97,0x68,0x78,0x6C,0x7C,0x8A,0x9A,0xE0,0xF0):
        if any(font[tile*16:(tile+1)*16]):
            raise ValueError('Une case de police réservée à l’extension est occupée.')
    words = struct.unpack('<2040H', tilemap)
    if any(word & 1023 in (0x209,0x219,0x20C,0x21C,0x222,0x227,0x22B,0x232,0x237,0x23B) for word in words):
        raise ValueError('Une case de police réservée possède déjà une référence.')
    for _, _, old, _, refs, _ in FIELDS:
        for offset in refs:
            for y in (0,1):
                expected = tuple(0x2200+col+y*16 for col in old) + (0x210F,)*(4-len(old))
                if struct.unpack_from('<4H', tilemap, offset+y*64) != expected:
                    raise ValueError('Référence source d’un libellé d’interface incompatible.')
    return font, tilemap


def entries(rom,jp=None):
    source_resources(rom)
    raw = rom[FONT:FONT+1979].hex()
    result = [dict(id=identifier, family='interface_graphics', category='menus', kind='message',
                 record_id=index, game_id=None, pointer_offset=None, offset=FONT,
                 length=1979, raw_hex=raw, english=english, subject=subject,
                 japanese='', jp_raw_hex='', jp_alignment='none', references=[], controls=[],
                 confidence='observed', build_support='compressed_interface', active=True,
                 french='', status='todo',
                 note=f'Commande graphique : maximum {len(columns)*8} pixels, lettres françaises et espaces. Affichage en capitales. '+('Les 24 premiers pixels sont aussi affichés au singulier dans la personnalisation ; TOUCHES y donne TOUCHE.' if identifier=='U009.message' else 'Libellé partagé entre les deux lignes du curseur.' if identifier in ('U004.message','U007.message','U008.message') else 'Les deux en-têtes connus des objets sont retouchés ensemble.' if identifier=='U000.message' else 'Les autres libellés système se retouchent séparément.'))
            for index, (identifier, english, _, columns, _, subject) in enumerate(FIELDS)]
    if jp is not None:
        jpmap,_=decompress(jp,MAP)
        references={'U020.message':('なかま',0x244),'U021.message':('しらべる',0x2C4),'U022.message':('おわり',0x344)}
        for row in result:
            if row['id'] in references:
                text,offset=references[row['id']]
                row.update(japanese=text,jp_raw_hex=(jpmap[offset:offset+8]+jpmap[offset+64:offset+72]).hex(),jp_alignment='native_template_bitmap')
                row['note']+=' Japonais vérifié sur les glyphes réellement référencés par la carte, pas sur les mêmes indices de police anglais.'
    return result



def paint(font, text, columns, compact=False):
    _, points = layout(text, compact)
    maximum = len(columns)*8
    pixels = {}
    for x, y in points:
        for dx in (-1,0,1):
            for dy in (-1,0,1):
                if 0 <= x+dx < maximum and 0 <= y+dy < 16:
                    pixels[x+dx,y+dy] = 2
    pixels.update({point:3 for point in points})
    for y in range(16):
        for x in range(maximum):
            tile = columns[x//8] + (y//8)*16
            address = tile*16 + y%8*2
            mask = 128 >> (x%8)
            color = pixels.get((x,y),0)
            for bit in (0,1):
                font[address+bit] = (font[address+bit] & (255^mask)) | (mask if color & (1<<bit) else 0)


def build(rom, selected, hud=(), bottom_bar_pv=False):
    font, tilemap = map(bytearray, source_resources(rom))
    by_id = {row['id']:row for row in selected}
    for identifier, english, _, columns, refs, _ in FIELDS:
        if identifier not in by_id or by_id[identifier]['french'] == english:
            continue
        text = by_id[identifier]['french']
        validate_text(identifier,text)
        paint(font,text,columns,identifier in COMPACT_IDS)
        for offset in refs:
            for y in (0,1):
                for index,col in enumerate(columns):
                    struct.pack_into('<H',tilemap,offset+y*64+index*2,0x2200+col+y*16)
    blank_tiles=set()
    extensions={'U004.message':(0x4F,), 'U015.message':(0x4B,), 'U016.message':(0x84,0x87), 'U017.message':(0x68,), 'U018.message':(0x6C,), 'U019.message':(0x8A,0xE0)}
    for identifier,english,*_ in FIELDS:
        if identifier in by_id and by_id[identifier]['french']!=english:
            blank_tiles.update(extensions.get(identifier,()))
    for offset in range(0,len(tilemap)-1,2):
        word=struct.unpack_from('<H',tilemap,offset)[0];tile=(word&1023)-512
        if tile in blank_tiles or tile-16 in blank_tiles:
            replacement=0x264 if tile in blank_tiles else 0x274
            struct.pack_into('<H',tilemap,offset,(word&~1023)|replacement)
    resources = [(FONT, font, FONT_CAPACITY), (MAP, tilemap, MAP_CAPACITY)]
    if hud or bottom_bar_pv:
        import thg_hud_status
        font0 = bytearray(decompress(rom, thg_hud_status.F0)[0])
        if hud:
            font0, font, tilemap = thg_hud_status.apply(font0, font, tilemap, hud)
        if bottom_bar_pv:
            import thg_bottom_bar
            thg_bottom_bar.validate(font0, tilemap)
            thg_bottom_bar.repaint(font0)
        resources = [(thg_hud_status.F0, font0, thg_hud_status.F0_CAPACITY),
                     (FONT, font, FONT_CAPACITY), (MAP, tilemap, MAP_CAPACITY)]
    result = []
    for address,data,capacity in resources:
        packed = compress_optimal(data)
        if len(packed) > capacity:
            raise ValueError(f'Interface : {len(packed)} octets compressés, allocation maximale{capacity}. Reformuler les libellés.')
        if decompress(packed)[0] != data:
            raise ValueError('Échec de vérification de l’interface recompressée.')
        result.append((address,packed))
    return result


CONFIG_IDS = frozenset(f'U{i:03d}.message' for i in range(4,15))
CONFIG_SOURCE = 0x1D3F5
CONFIG_END = 0x1D43C
CONFIG_OPERANDS = (0x155D9,0x155DE)
CONFIG_SIGNATURE = bytes.fromhex('a9f58dd718a9d38dd818a9838dd918')
CONFIG_ORIGINAL = bytes.fromhex('a1a2a311aeafb011116d6e6f11118f9000a1a2a31195969711116d6e6f11118f90006566676811111111118c8d8e11117e7f80009c9d9e111111111111767778111171727374ff')


def config_stream(rom, selected):
    rows={r['id']:r for r in selected if r['id'] in CONFIG_IDS|CUSTOM_IDS}
    if not rows:return None
    if rom[0x155D8:0x155E7]!=CONFIG_SIGNATURE or rom[CONFIG_SOURCE:CONFIG_END]!=CONFIG_ORIGINAL:
        raise ValueError('Flux ou pointeur des réglages incompatible.')
    data=CONFIG_ORIGINAL
    if 'U004.message' in rows and rows['U004.message']['french']!='CURSOR':
        data=data.replace(bytes.fromhex('a1a2a311'),bytes.fromhex('a1a2a370'))
    if ('U008.message' in rows and rows['U008.message']['french']!='SAVE') or ('U019.message' in rows and rows['U019.message']['french']!='SAVE'):
        # Existing MEMORY tiles provide four cells without moving option columns.
        data=data.replace(bytes.fromhex('8f9000'),bytes.fromhex('9192939400'))
    return data


CUSTOM_IDS=frozenset(f'U{i:03d}.message' for i in range(15,20))
BATTLE_IDS=frozenset(f'U{i:03d}.message' for i in range(20,23))
COMPACT_IDS=CONFIG_IDS|CUSTOM_IDS|BATTLE_IDS
CUSTOM_SOURCE=0x1D43F
CUSTOM_END=0x1D476
CUSTOM_OPERANDS=(0x15518,0x1551D)
CUSTOM_SIGNATURE=bytes.fromhex('a93f8dd718a9d48dd818a9838dd918')
CUSTOM_ORIGINAL=bytes.fromhex('11656667111195969711696a6b00116566671111959697001165666711119fa01111696a6b001165666711115f6011117a7b7c008f90ff')


def custom_stream(rom, selected):
    rows={r['id']:r for r in selected if r['id'] in CUSTOM_IDS}
    if not rows:return None
    if rom[0x15517:0x15526]!=CUSTOM_SIGNATURE or rom[CUSTOM_SOURCE:CUSTOM_END]!=CUSTOM_ORIGINAL:
        raise ValueError('Flux ou pointeur de personnalisation incompatible.')
    data=CUSTOM_ORIGINAL
    # Original Japanese distinguishes the two windows; use native digit glyphs.
    data=data.replace(bytes.fromhex('95969711'),bytes.fromhex('95969702'),1)
    data=data.replace(bytes.fromhex('95969700'),bytes.fromhex('9596970300'),1)
    substitutions={
        'U015.message':('696a6b','696a6b6c'),
        'U016.message':('9fa01111','9fa08588'),
        'U017.message':('5f601111','5f607911'),
        'U018.message':('7a7b7c','7a7b7c7d'),
        'U019.message':('8f90ff','8f908bb1ff'),
    }
    originals={field[0]:field[1] for field in FIELDS}
    for identifier,(old,new) in substitutions.items():
        if identifier in rows and rows[identifier]['french']!=originals[identifier]:
            data=data.replace(bytes.fromhex(old),bytes.fromhex(new))
    return data
