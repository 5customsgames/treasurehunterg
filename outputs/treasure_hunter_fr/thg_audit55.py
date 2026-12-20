"""Optional Alpha 55 extension: 147 verified untranslated strings found outside Alpha 54.

Covers:
- 3 combat announcements (F8:1E) outside the 0x0277D0 pointer table (inline only)
- 1 priest donation line (D09E0FE, from audit47 ouverts.tsv, inline)
- 12 ending cast roll cards (05D4FD..05D70F, same header 0561d88b0f as D05D513..D05D6F9)
- 131 standalone event lines (0F, 10, 0E81) from audit47 probables.tsv

The 14 absorbed 'suite de fenêtre' tails (already handled by their parent F8:06
relocation in Alpha 54) are intentionally excluded.
"""
import hashlib
import json
from pathlib import Path
from thg_codec import encode, special_tokens, SOURCE_SHA256

LABELS = {
    'audit_extra': 'Oublis vérifiés (Alpha 55)',
    'battle_objectives_extra': 'Consignes hors table (Alpha 55)',
}
DIGEST = '2d8ee89f2333c7fcda524316c33eb9ed1f1f7f959aaa8e31f6dbc1e06a80712c'


def sources(rom=None):
    data = Path(__file__).with_name('audit_windows55.json').read_bytes()
    if hashlib.sha256(data).hexdigest() != DIGEST:
        raise ValueError('Sources Alpha55 modifiées ou incompatibles.')
    entries = json.loads(data)
    rows = []
    for e in entries:
        p = e['offset']
        ln = e['length']
        if rom is not None:
            if rom[p - 5:p].hex() != e['header_en']:
                raise ValueError('En-tête Alpha55 incompatible ' + e['id'])
            if rom[p + ln - 1:p + ln + 3].hex() != e['tail']:
                raise ValueError('Bornes Alpha55 incompatibles ' + e['id'])
            if rom[p:p + ln].hex() != e['raw_hex']:
                raise ValueError('Signature Alpha55 incompatible ' + e['id'])
        note = (
            'Écriture en place bornée Alpha55. Affichage à vérifier dans Mesen.'
            if e['build_support'] == 'event_inline'
            else 'Relocalisation F8:06 / trampoline Alpha55. Affichage à vérifier dans Mesen.'
        )
        rows.append(dict(
            id=e['id'],
            family='audit55',
            category=e['category'],
            kind=e['kind'],
            record_id=None,
            game_id=None,
            pointer_offset=None,
            offset=p,
            length=ln,
            raw_hex=e['raw_hex'],
            english=e['english'],
            japanese=e['japanese'],
            references=e['references'],
            controls=e['controls'],
            active=True,
            build_support=e['build_support'],
            french='',
            status='todo',
            note=note,
        ))
    return rows


def attach(project):
    if project.get('source_sha256') != SOURCE_SHA256:
        return
    assets = project.setdefault('assets', [])
    by_id = {x['id']: x for x in project['entries'] + assets}
    missing = []
    for row in sources():
        old = by_id.get(row['id'])
        if old is None:
            missing.append(row)
        elif any(old.get(k) != row[k] for k in row if k not in ('status', 'note', 'french')):
            raise ValueError('Conflit de source Alpha55 ' + row['id'])
    assets.extend(missing)
    for k, label in LABELS.items():
        project.setdefault('categories', {}).setdefault(k, dict(label=label, extraction='partial'))


def validate(row, rom, font, widths):
    text = row['french']
    if not row['active']:
        raise ValueError('Source en consultation uniquement.')
    if special_tokens(row['english']) != special_tokens(text):
        raise ValueError('Conserver toutes les commandes et leur ordre.')
    raw = encode(text)
    if len(raw) > 240 or any(b in (254, 255) for b in raw):
        raise ValueError('Maximum 240 octets, sans terminateur.')
    if row['category'] == 'battle_objectives_extra':
        capacity = row['length'] - 1
        if not text.startswith('<F8:1E>') or any(not p.strip() for p in text[7:].split('\n')):
            raise ValueError('Conserver <F8:1E> au début et remplir chaque ligne.')
        if len(raw) > capacity:
            raise ValueError(f'Consigne hors table limitée à {capacity} octets en place.')
        measured = widths(raw, rom, font)
        if len(measured) > 2 or max(measured) > 224:
            raise ValueError('Consigne limitée à deux lignes de 224 px.')
        return raw, measured
    if row['build_support'] == 'event_inline':
        capacity = row['length'] - 1
        if not text.strip() or len(raw) > capacity:
            raise ValueError(f'La fenêtre dispose de {capacity} octets avant le terminateur.')
        measured = widths(raw, rom, font)
        padded = widths(raw.ljust(capacity, b'\x11'), rom, font)
        if len(measured) > row['english'].count('\n') + 1 or any(w > 216 for w in padded):
            raise ValueError('Conserver le nombre de lignes d’origine au maximum, 216 px par ligne.')
        return raw, measured
    # far_stream: F8:06 jump or 2-byte dictionary trampoline for short (3 <= length < 6) slots
    if not text.strip():
        raise ValueError('Texte vide.')
    if row['length'] < 3 and len(raw) + 1 != row['length']:
        raise ValueError('Réplique trop courte pour une redirection.')
    measured = widths(raw, rom, font)
    if any(w > 216 for w in measured):
        raise ValueError('Largeur provisoire dépassée (216 px par ligne).')
    return raw, measured
