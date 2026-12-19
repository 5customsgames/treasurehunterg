"""Bannières de lieux en jeu (bloc candidat 0x2472A7) — éditable, drapeau projet requis.

Démontré : ce bloc contient les libellés de zone en glyphes événements
(« Aged Cave », « Sebia », …) aux mêmes offsets en EN et JP, mais aucun
hook de lecture PRG 0x2472A7-0x247400 (et miroirs SRAM) ne s'est déclenché
sur dix exécutions Mesen couvrant le prologue, l'auberge et la grotte, et le
test A/B (« Aged Cave » → « ZZZZ ZZZZ ») n'a produit aucune différence sur
1175 frames. Le consommateur de la ressource n'est donc pas observé :
l'édition est permise dans l'atelier mais le build n'écrit le pool que si le
drapeau projet `place_banners_active` est vrai ; drapeau éteint, la ROM de
référence est reproduite octet pour octet.

Capacités natives mesurées : pool contigu 0x2472A7 → 0x247540 (665 octets,
gap FF libre jusqu'au bloc d'événements suivant) ; largeur de rendu 16
caractères (2 lignes × 8,mesure des étiquettes de sauvegarde natives).
Police événement : glyphes A-Z a-z espace ' . , - uniquement, pas d'accents
ni de chiffres connus — les traductions n'en utilisent pas (le pool
d'accents de thg_places appartient à la petite police de sauvegarde, autre
ressource).
"""
from thg_codec import japanese_view
from thg_tool import GLYPHS, REVERSE

BLOCK = 0x2472A7
END = 0x247400          # limite historique de balayage (contenu + padding FF)
GAP_END = 0x247540      # gap FF natif : capacité libre mesurée jusqu'ici
CAPACITY = GAP_END - BLOCK   # 665 octets
MAX_TEXT = 16           # 2 lignes × 8 caractères (étiquettes de sauvegarde natives)
CHARSET = frozenset(REVERSE)
NOTE = ('Ressource décodée, consommateur non observé — édition sans effet prouvé en jeu '
        '(A/B : 0 différence sur 1175 frames, hooks de lecture jamais déclenchés). Écriture au '
        'build uniquement si le drapeau projet place_banners_active est actif. Pool contigu '
        '2472A7-247540 (665 octets), police événement sans accents ni chiffres. '
        'Voir work/review/place_banners/RAPPORT.md et place_banners_decode.json.')

# Brouillons français : glossaire P000..P027 d'abord, puis sens japonais décodé
# (alpha19) ; sans accents (police événement). PB044 : glyphe japonais 王 (roi)
# <J:1AE> non résolu — laissé vide pour conserver l'original.
FR_DRAFTS = {
    'PB000': "Rouen",            # ルーリの — nom propre, alpha19
    'PB001': "Sebia",            # セビアの — glossaire P001
    'PB002': "Foret d'Irato",    # イラートの森 — glossaire P002 (sans accent)
    'PB003': "Tania",            # タニアの — glossaire P003
    'PB004': "Foret des Chats",  # 猫森 — alpha19
    'PB005': "Grotte d'Irato",   # イラートのドウクツ — glossaire P000 exact
    'PB006': "Mont Abnoba",      # アブノバ山 — alpha19
    'PB007': "Tour du Demon",     # 魔人の塔 — glossaire P006 exact
    'PB008': "Gorgo-bina",       # ゴルゴビナの — glossaire P004
    'PB009': "Port d'Akrass",    # アクラスの港 — glossaire P011 exact
    'PB010': "Ravi",             # ラヴィの — glossaire P017
    'PB011': "Ecole de Falua",   # ファルアの学校 — glossaire P025 (sans accent)
    'PB012': "Bois du chateau", # 城のウラの森 — sens JP, alpha19 abrégé
    'PB013': "Haama",            # ハームの — nom propre, alpha19
    'PB014': "Rekur",            # レクルの — glossaire P019
    'PB015': "Unoi",             # ウノイの — glossaire P018
    'PB016': "Pyramide",         # ピラミッド — alpha19
    'PB017': "Grande pyramide",  # 大ピラミッド — glossaire P016
    'PB018': "Grotte d'Herman",  # ヘルマンの洞窟 — glossaire P008 exact
    'PB019': "Rouen en flammes", # ルーリの火事 — alpha19
    'PB020': "Chateau d'Aroshu", # アロシュ城 — glossaire P027 (sans accent)
    'PB021': "Tour de Babel",    # バベルの塔 — glossaire P012 exact
    'PB022': "Grotte souterr.",  # 地下の洞窟 — alpha19 abrégé à 15
    'PB023': "Foret d'Ara",      # アラの森 — alpha19 (sans accent)
    'PB024': "Foret d'Ui",       # ウイの森 — alpha19 (sans accent)
    'PB025': "Racine Arbre-M.",  # 世界樹の根 — style glossaire « Arbre-M. »
    'PB026': "Pays de l'Arbre",  # 世界樹の国 — glossaire P023 exact
    'PB027': "Colline Piesura",  # ピエスラ丘 — alpha19 abrégé
    'PB028': "Ile des Koropok.",  # コロボックル島 — glossaire P010 (sans accent)
    'PB029': "Grotte Koropok.",  # コロボックルの洞窟 — alpha19 abrégé
    'PB030': "Cite souterraine", # 地下都市 — alpha19 (sans accent)
    'PB031': "Foret de Zaza",    # ザザの森 — alpha19 (sans accent)
    'PB032': "Foret de Muban",   # ムバンの森 — alpha19 (sans accent)
    'PB033': "Foret de Suko",    # スコの森 — alpha19 (sans accent)
    'PB034': "Foret d'Herman",   # ヘルマンの森 — alpha19 (sans accent)
    'PB035': "Foret de Noie",    # ノイエの森 — alpha19 (sans accent)
    'PB036': "Foret de Dahara",  # ダハラの森 — glossaire P026 (sans accent)
    'PB037': "Chateau Atlantis", # アトランティスの城 — alpha19 abrégé
    'PB038': "Canal souterrain", # 地下水路 — alpha19 exact
    'PB039': "Passage de Hello", # ハローの地下通路 — glossaire P013 exact
    'PB040': "Machine enreg.",  # 鉄の鳥 — glossaire P022 (sans accent)
    'PB041': "Cristal ouvert",   # クリスタル開放 — alpha19 abrégé
    'PB042': "Ouverture",        # オープニング
    'PB043': "Carte du monde",   # ワールドマップ
    'PB044': "Roi",                 # <J:1AE> non résolu — conserver l'original
    'PB045': "Baleine",          # クジラ
    'PB046': "Mini-jeu",         # サブゲーム
}


def event_text(raw):
    return ''.join(GLYPHS.get(b, f'<{b:02X}>') for b in raw)


def decode_block(rom, limit=END):
    """Chaînes FF-terminées non vides de la zone ; le FF terminal est conservé."""
    entries = {}
    i = BLOCK
    while i < limit:
        if rom[i] == 0xFF:
            i += 1
            continue
        j = rom.find(b'\xff', i, limit)
        if j < 0:
            break
        entries[i] = rom[i:j + 1]
        i = j + 1
    return entries


def validate_text(identifier, text):
    if identifier not in {f'PB{index:03d}' for index in range(47)}:
        raise ValueError('Bannière de lieu inconnue.')
    if not text:
        raise ValueError(f'{identifier} : bannière vide.')
    if '\n' in text:
        raise ValueError(f'{identifier} : bannière sur une seule ligne, pas de saut de ligne.')
    if len(text) > MAX_TEXT:
        raise ValueError(f'{identifier} : {len(text)} caractères, maximum {MAX_TEXT} '
                         '(deux lignes de huit, mesure des étiquettes de sauvegarde natives).')
    forbidden = sorted(set(text) - CHARSET)
    if forbidden:
        raise ValueError(f'{identifier} : police événement sans accents ni chiffres — '
                         f'caractères interdits : {"".join(forbidden)}.')
    return bytes(REVERSE[ch] for ch in text), [len(text) * 8]


def entries(rom, jp=None):
    found = decode_block(rom)
    japanese = decode_block(jp) if jp is not None else {}
    rows = []
    for index, (offset, raw) in enumerate(sorted(found.items())):
        identifier = f'PB{index:03d}'
        jp_raw = japanese.get(offset, b'')
        jp_text = ''
        if jp_raw:
            try:
                jp_text, _ = japanese_view(jp, offset)
            except ValueError:
                jp_text = '<tronqué>'
        rows.append(dict(id=identifier, family='place_banners', category='place_banners',
                         kind='name', record_id=index, game_id=offset, pointer_offset=None, offset=offset,
                         length=len(raw) - 1, raw_hex=raw.hex(), english=event_text(raw[:-1]),
                         subject=f'Bannière de zone candidate {offset:06X}', japanese=jp_text,
                         jp_raw_hex=jp_raw.hex(), jp_alignment='same_start_candidate' if jp_raw else 'none',
                         references=[], controls=[], active=True, build_support='place_banner_pool',
                         confidence='resource_structure', french=FR_DRAFTS[identifier], status='draft',
                         note=NOTE))
    return rows


def build(rom, rows):
    """Reconstruit le pool contigu 2472A7 ; les entrées sans french gardent leurs octets d'origine.

    Les padding FF intermédiaires sont absorbés (pool contigu) ; le résultat est
    padé en FF jusqu'à la capacité mesurée. Les offsets des entrées suivantes
    changent : le consommateur n'est pas observé, d'où le drapeau projet.
    """
    by_id = {row['id']: row for row in rows}
    found = decode_block(rom)
    if len(found) != 47:
        raise ValueError('Bloc candidat 2472A7 incompatible (47 entrées attendues).')
    out = bytearray()
    for index, (offset, raw) in enumerate(sorted(found.items())):
        row = by_id.get(f'PB{index:03d}')
        text = row.get('french', '') if row else ''
        if text:
            encoded, _ = validate_text(row['id'], text)
            out += encoded + b'\xff'
        else:
            out += raw
    if len(out) > CAPACITY:
        raise ValueError(f'Pool 2472A7 : {len(out)} octets, capacité native mesurée {CAPACITY}.')
    return bytes(out) + bytes(CAPACITY - len(out))
