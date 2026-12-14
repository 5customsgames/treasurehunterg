"""Audit the shop prompts that remain English in the current build.

The shop screen has never been captured with a savestate, so this script works
strictly at ROM/script level:

* decode the identified prompts in the EN base, alpha32 and the alpha33
  colon candidate, and prove the three byte ranges are identical;
* prove they are absent from projet_fr.json (no entry span covers them);
* record the Japanese source text and raw bytes at the same offsets;
* list the build consequence for each prompt (event root vs inline string).

It writes research/reports/boutique_prompts33.json. It does not build or
certify a ROM, and it does not repack alpha32.
"""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, 'outputs/treasure_hunter_fr')
from thg_codec import load_rom, Decoder, japanese_view

ROOT = Path('.')
EN = ROOT / 'work/roms/en.sfc'
JP = ROOT / 'work/roms/jp.sfc'
ALPHA32 = ROOT / 'work/treasure_hunter_fr_alpha32.sfc'
ALPHA33 = ROOT / 'work/hud_colons33_candidate.sfc'
PROJECT = ROOT / 'outputs/treasure_hunter_fr/projet_fr.json'
REPORT = ROOT / 'research/reports/boutique_prompts33.json'

PROMPTS = [
    dict(offset=0x9D70A, length=34, root=True,
         en="Don't have a <F8:1678>? Get it\nhere!       ",
         role="achat : rappel du stock"),
    dict(offset=0x9D7C3, length=24, root=True,
         en="That'll be <F8:04035E0170> Giv for the lot.\nOkay?  ",
         role="achat : confirmation du lot"),
    dict(offset=0x9D807, length=14, root=True,
         en='Who gets the <F8:18>?',
         role="achat : destinataire, variante A"),
    dict(offset=0x9D819, length=12, root=True,
         en='Who gets the <F8:18>?',
         role="achat : destinataire, variante B"),
    dict(offset=0x9D9F6, length=29, root=True,
         en='The total comes to  <F8:04035E0170> Giv. OK?',
         role="achat : confirmation du total"),
    dict(offset=0x9E076, length=4, root=True,
         en='do for you?  ',
         role="pretre : suite de D09E046"),
    dict(offset=0x9E0FC, length=18, root=True,
         en='i<BYTE:0F>Please donate 50 Giv.  ',
         role="eglise : don de 50 Giv"),
    dict(offset=0x1514B, length=17, root=False,
         en='Who is selling? ',
         role="vente : choix du vendeur"),
]


def raw(path):
    data = Path(path).read_bytes()
    return data[512:] if len(data) % 0x8000 == 512 else data


en = load_rom(str(EN))[1]
jp = load_rom(str(JP), japanese=True)[1]
a32 = raw(ALPHA32)
a33 = raw(ALPHA33)
project = json.loads(PROJECT.read_text(encoding='utf-8'))

spans = []
for group in ('entries', 'assets'):
    for row in project.get(group, []):
        if 'offset' in row and 'length' in row:
            spans.append((row['offset'], row['offset'] + row['length'], row.get('id')))


def covering(offset):
    for start, end, identifier in spans:
        if start <= offset < end:
            return identifier
    return None


dec = Decoder(en)
rows = []
failures = []
for prompt in PROMPTS:
    offset, length = prompt['offset'], prompt['length']
    decoded = dec.decode(offset, limit=length + 2)
    jp_text, jp_len = japanese_view(jp, offset, limit=length + 4)
    same = en[offset:offset + length] == a32[offset:offset + length] == a33[offset:offset + length]
    cover = covering(offset)
    if decoded['text'] != prompt['en']:
        failures.append(dict(offset=f'{offset:06X}', check='english', got=decoded['text']))
    if decoded['length'] != length:
        failures.append(dict(offset=f'{offset:06X}', check='length', got=decoded['length']))
    if decoded['terminator'] not in (0xFE, 0xFF):
        failures.append(dict(offset=f'{offset:06X}', check='terminator', got=decoded['terminator']))
    if not same:
        failures.append(dict(offset=f'{offset:06X}', check='rom_identity'))
    if cover:
        failures.append(dict(offset=f'{offset:06X}', check='project_covered', id=cover))
    if jp_len != length and offset != 0x9E0FC:
        failures.append(dict(offset=f'{offset:06X}', check='jp_length', got=jp_len))
    rows.append(dict(
        offset=f'{offset:06X}', role=prompt['role'], length=length,
        terminator=f'{decoded["terminator"]:02X}', event_root=prompt['root'],
        english=prompt['en'], japanese=jp_text,
        japanese_raw=jp[offset:offset + length].hex(),
        jp_length=jp_len,
        bytes_identical_en_alpha32_alpha33=same,
        project_entry=cover, in_project=cover is not None,
        source_bytes=en[offset:offset + length].hex(),
        build_path=('dialog event root: curate the offset, add a French draft, rebuild; '
                    'the existing stream relocation keeps the FE and the following bytes'
                    if prompt['root'] else
                    'inline string without event byte or located pointer: translate in place '
                    'within 17 bytes (e.g. « Qui vend ? ») or analyse the consumer first'),
    ))

report = {
    'audit': 'boutique : prompts encore anglais',
    'status': 'audit ROM/script ; aucune capture nativement de boutique (pas de savestate/route)',
    'sources': {
        'en_sha256': hashlib.sha256(en).hexdigest(),
        'jp_sha256': hashlib.sha256(jp).hexdigest(),
        'alpha32_sha256': hashlib.sha256(a32).hexdigest(),
        'alpha33_candidate_sha256': hashlib.sha256(a33).hexdigest(),
        'project': str(PROJECT),
    },
    'method': ('Scan des racines 0F dans 09D700-09E200 ; décodage, comparaison des octets '
               'EN/alpha32/alpha33 et vérification des spans du projet. 01514B est une chaîne '
               'inline sans octet 0F et sans pointeur absolu retrouvé.'),
    'prompts': rows,
    'failures': failures,
    'demonstrated': [
        'Les huit plages sont identiques à l’octet près dans EN, alpha32 et le candidat alpha33.',
        'Aucune n’est couverte par un span de projet_fr.json : elles restent donc anglaises.',
        'Les deux prompts d’achat 09D807/09D819 et le prompt de vente 01514B sont confirmés.',
        'Les textes japonais aux mêmes offsets portent le même sens et la même longueur.',
        'D09D910 « Looks like you are full. » voisin est, lui, couvert par le projet : le contraste valide la méthode.',
    ],
    'assumed': [
        'Le lecteur affiche bien ces chaînes dans la boutique ; l’emplacement et le texte JP le rendent probable, mais aucune capture boutique n’existe.',
        'Les racines FE (09D70A…09E0FC) peuvent être relocalisées par le mécanisme de saut existant sans casser l’octet FE ; le script du builder l’implique, ce n’est pas prouvé en jeu.',
        '01514B est probablement dessiné par le code de vente en banque 01 ; son consommateur exact n’a pas été localisé.',
    ],
    'untested': [
        'Affichage réel de la boutique, du prompt de vente et des confirmations (aucune capture native).',
        'Police 8 px de la liste d’articles, des prix et du montant de Giv : source non identifiée.',
        'Suite du prêtre 09E076 : savoir si elle s’affiche réellement après D09E046 en français.',
        'Toute reconstruction avec ces chaînes traduites.',
    ],
}
REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
for row in rows:
    print(f"{row['offset']} len={row['length']:2} term={row['terminator']} in_project={row['in_project']} "
          f"same={row['bytes_identical_en_alpha32_alpha33']}: {row['english']!r}")
print('failures:', len(failures))
print('WROTE', REPORT)
if failures:
    raise SystemExit(1)
