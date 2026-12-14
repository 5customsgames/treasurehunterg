"""Audit user-visible prompts that the current project does not cover.

The shop audit (boutique_prompts33.json) covered the shop and church prompts.
This audit extends the same ROM/script method to other unobserved windows:

* the six inn prompts that ask for the night price;
* the frog/item sale, purchase and confirmation prompts;
* two gate prompts;
* two quest/companion prompts.

Every listed root is FE-terminated. The script proves it is outside every
projet_fr.json span and byte-identical in the EN base, alpha32 and the alpha33
colon candidate. It records the Japanese source at the same offset.

For every root the script also searches the whole ROM for the 3-byte
little-endian and big-endian CPU addresses (pc_to_cpu), because the shop
audit could not locate an absolute pointer for its roots either. The result
is recorded per prompt; a hit is not a proof of consumer.

It does not build a ROM and does not claim the list is exhaustive: a scan of
all 0F-prefixed FE strings returns thousands of candidates, most of them code
noise or fragments. Only the entries below are curated as user-visible
transaction/window text.

It writes research/reports/unobserved_prompts33.json.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, 'outputs/treasure_hunter_fr')
from thg_codec import load_rom, Decoder, japanese_view, pc_to_cpu

ROOT = Path('.')
EN = ROOT / 'work/roms/en.sfc'
JP = ROOT / 'work/roms/jp.sfc'
ALPHA32 = ROOT / 'work/treasure_hunter_fr_alpha32.sfc'
ALPHA33 = ROOT / 'work/hud_colons33_candidate.sfc'
PROJECT = ROOT / 'outputs/treasure_hunter_fr/projet_fr.json'
REPORT = ROOT / 'research/reports/unobserved_prompts33.json'

PROMPTS = [
    # Inns: the welcome line and the price confirmation.
    dict(offset=0x9BE60, length=46, kind='inn', role='Sebia : accueil et prix'),
    dict(offset=0x9BEC1, length=34, kind='inn', role='Sebia : confirmation'),
    dict(offset=0x9BF5B, length=54, kind='inn', role='Akrass : accueil et prix'),
    dict(offset=0x9BFBB, length=29, kind='inn', role='Akrass : confirmation'),
    dict(offset=0x9BFF8, length=19, kind='inn', role='Ravi : prix par nuit'),
    dict(offset=0x9C010, length=13, kind='inn', role='dormir maintenant ?'),
    # Item / frog sale and purchase confirmations.
    dict(offset=0x1793E, length=15, kind='trade', role='vente : « Got anything for me? »'),
    dict(offset=0xA2641, length=21, kind='trade', role='vente de grenouille : offre'),
    dict(offset=0xA2675, length=48, kind='trade', role='vente de grenouille : 10 Giv'),
    dict(offset=0xA6DD2, length=51, kind='trade', role='vente : extrait de grenouille'),
    dict(offset=0xA6F59, length=41, kind='trade', role='vente : remède'),
    dict(offset=0xA74C5, length=15, kind='trade', role='vente de grenouille : offre'),
    dict(offset=0xA74EE, length=48, kind='trade', role='vente de grenouille : 15 Giv'),
    dict(offset=0xB9C54, length=11, kind='trade', role='Galgaga : « this frog? »'),
    dict(offset=0xB9C6D, length=31, kind='trade', role='Galgaga : échange Hi-potion'),
    dict(offset=0x191492, length=50, kind='trade', role='vente groupée : confirmation'),
    dict(offset=0x191552, length=38, kind='trade', role='vente : 280 Giv par objet'),
    dict(offset=0x19167D, length=20, kind='trade', role='marchand : achat ou vente ?'),
    dict(offset=0x1916C0, length=17, kind='trade', role='marchand : 5 pour 100 Giv'),
    dict(offset=0x19177E, length=49, kind='trade', role='vente : 8 Giv par grenouille'),
    dict(offset=0x191831, length=36, kind='trade', role='vente : bottes puantes'),
    dict(offset=0x191933, length=30, kind='trade', role='vente : 1200 Giv'),
    dict(offset=0x191AA4, length=42, kind='trade', role='vente : total'),
    dict(offset=0x191B2D, length=45, kind='trade', role='vente : poupée 1220 Giv'),
    # Gate prompts.
    dict(offset=0x1933E7, length=45, kind='gate', role='porte : Hi-potion'),
    dict(offset=0x193535, length=14, kind='gate', role='porte : « Are you a bother? »'),
    # Quest / companion prompts.
    dict(offset=0x9D5A6, length=52, kind='quest', role='prisonnier évadé : aide'),
    dict(offset=0x9ECDF, length=48, kind='quest', role='chèvre : accompagner ?'),
]


def raw(path):
    data = Path(path).read_bytes()
    return data[512:] if len(data) % 0x8000 == 512 else data


en = load_rom(str(EN))[1]
jp = load_rom(str(JP), japanese=True)[1]
a32 = raw(ALPHA32)
a33 = raw(ALPHA33)
decoder = Decoder(en)
project = json.loads(PROJECT.read_text(encoding='utf-8'))

spans = []
for group in ('entries', 'assets'):
    for row in project.get(group, []):
        if 'offset' in row and 'length' in row:
            spans.append((row['offset'], row['offset'] + row['length'],
                          row.get('id')))


def covering(offset):
    for start, end, identifier in spans:
        if start <= offset < end:
            return identifier
    return None


def pointer_hits(offset):
    """Locate 3-byte LE/BE CPU-address candidates for a ROM offset.

    A hit is a candidate only: it may be code, data or an unrelated value.
    """
    cpu = pc_to_cpu(offset)
    hits = {}
    for label, pattern in (('le', cpu.to_bytes(3, 'little')),
                           ('be', cpu.to_bytes(3, 'big'))):
        found = []
        start = 0
        while True:
            index = en.find(pattern, start)
            if index < 0:
                break
            found.append(f'{index:06X}')
            start = index + 1
        hits[label] = found
    return dict(cpu=f'{cpu:06X}', **hits)


rows = []
failures = []
for prompt in PROMPTS:
    offset = prompt['offset']
    length = prompt['length']
    decoded = decoder.decode(offset, limit=length + 1)
    text = decoded['text']
    term = decoded['terminator']
    jp_text, _ = japanese_view(jp, offset, limit=length + 1)
    covered = covering(offset)
    same32 = en[offset:offset + length] == a32[offset:offset + length]
    same33 = en[offset:offset + length] == a33[offset:offset + length]
    row = dict(
        offset=f'{offset:06X}', length=length, kind=prompt['kind'],
        role=prompt['role'], english=text, japanese=jp_text,
        terminator=f'{term:02X}', covered_by=covered,
        identical_alpha32=same32, identical_alpha33=same33,
        end_offset=f'{offset + length:06X}',
        pointer_candidates=pointer_hits(offset),
    )
    rows.append(row)
    if term != 0xFE:
        failures.append(f'{offset:06X}: terminator {term:02X}, expected FE')
    if covered:
        failures.append(f'{offset:06X}: covered by {covered}')
    if not same32 or not same33:
        failures.append(f'{offset:06X}: bytes differ from alpha32/alpha33')
    if not text.strip() or not any(c.isalpha() for c in text):
        failures.append(f'{offset:06X}: no English text')

by_kind = {}
for row in rows:
    by_kind.setdefault(row['kind'], 0)
    by_kind[row['kind']] += 1

no_pointer = [row['offset'] for row in rows
              if not row['pointer_candidates']['le']
              and not row['pointer_candidates']['be']]
with_pointer = [(row['offset'], row['pointer_candidates'])
                for row in rows
                if row['pointer_candidates']['le']
                or row['pointer_candidates']['be']]

report = dict(
    method='ROM/script only; no native shop or inn capture exists.',
    scope=('Six inn prompts, item/frog trade prompts, two gate prompts and '
           'two quest/companion prompts, all FE-terminated and outside the '
           'curated project spans.'),
    counts=dict(total=len(rows), by_kind=by_kind),
    shop_reference='research/reports/boutique_prompts33.json',
    pointer_search=dict(
        note=('Whole-ROM search for the 3-byte little-endian and big-endian '
              'CPU addresses (pc_to_cpu). A hit is a candidate only, not a '
              'proof of consumer.'),
        no_candidate=no_pointer,
        candidates=[dict(offset=off, **hits) for off, hits in with_pointer],
    ),
    prompts=rows,
    failures=failures,
    limits=[
        'The list is curated, not exhaustive: a raw 0F+FE scan returns '
        'thousands of candidates, most of them code noise or fragments.',
        f'{len(no_pointer)} of {len(rows)} roots have no 3-byte LE/BE CPU '
        'address candidate anywhere in the ROM; the engine must reach them '
        'by another mechanism (relative reference or runtime computation), '
        'which remains untested.',
        'The BE byte-sequence candidates listed under pointer_search are '
        'unverified and probably false positives; they are recorded for '
        'transparency only.',
        'No native capture of an inn, sale or gate window exists; byte '
        'identity proves the current build still contains the English text.',
        'The 8 px shop list/price/Giv renderer is still not identified.',
    ],
)

REPORT.write_bytes(json.dumps(report, ensure_ascii=False, indent=2)
                   .encode('utf-8'))
print(json.dumps(dict(counts=report['counts'], failures=failures,
                      pointer_no_candidate=len(no_pointer),
                      pointer_candidates=[off for off, _ in with_pointer]),
                 ensure_ascii=False, indent=2))
for row in rows:
    print(f"{row['offset']} {row['kind']:5} {row['role']}: {row['english'][:70]!r}")
if failures:
    raise SystemExit(1)
