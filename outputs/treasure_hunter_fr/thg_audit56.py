"""Optional Alpha 56 extension: 4 remaining EN omissions + 3 raw-JP leaks from the EN v1.0b2 patch.

- 4 omissions (event_inline, strictly in-place): D0B3512, D0B3534, D0B3564, D0BBBCE
- 3 EN-patch raw-JP leaks (far_stream F8:06 jump):
    D087A24 ('AjeQ?' -> JP 'あやまち？')
    D094F23 ('GSKe... If...' -> JP 'ヘルさま、わたくしも / 逃げちまいまぁぁぁす！')
    D094F44 ('GSKe! ... If...' -> JP 'ヘルさま！ われわれも / いっしょに 逃げまぁぁぁぁぁぁす！')
"""
import hashlib
import json
from pathlib import Path
from thg_codec import encode, special_tokens, SOURCE_SHA256

LABELS = {
    'audit_fixes56': 'Correctifs finaux EN/JP (Alpha 56)',
}
DIGEST = 'fdddd8e90e94b6f656a1954620e6aca4322bacb5dd682de5f1ff00e38736a857'


def sources(rom=None):
    data = Path(__file__).with_name('audit_windows56.json').read_bytes()
    if hashlib.sha256(data).hexdigest() != DIGEST:
        raise ValueError('Sources Alpha56 modifiées ou incompatibles.')
    entries = json.loads(data)
    rows = []
    for e in entries:
        p = e['offset']
        ln = e['length']
        if rom is not None:
            if rom[p - 5:p].hex() != e['header_en']:
                raise ValueError('En-tête Alpha56 incompatible ' + e['id'])
            if rom[p + ln - 1:p + ln + 3].hex() != e['tail']:
                raise ValueError('Bornes Alpha56 incompatibles ' + e['id'])
            if rom[p:p + ln].hex() != e['raw_hex']:
                raise ValueError('Signature Alpha56 incompatible ' + e['id'])
        note = (
            'Oubli EN écrit en place (Alpha56).'
            if e['source_type'] == 'omission_en'
            else 'Octets JP bruts laissés dans la ROM EN v1.0b2 ; restauré depuis le japonais (Alpha56).'
        )
        rows.append(dict(
            id=e['id'],
            family='audit56',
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
            raise ValueError('Conflit de source Alpha56 ' + row['id'])
    assets.extend(missing)
    for k, label in LABELS.items():
        project.setdefault('categories', {}).setdefault(k, dict(label=label, extraction='partial'))


def validate(row, rom, font, widths):
    text = row['french']
    if not row['active']:
        raise ValueError('Source en consultation uniquement.')
    if row.get('kind') != 'en_jp_leak':
        if special_tokens(row['english']) != special_tokens(text):
            raise ValueError('Conserver toutes les commandes et leur ordre.')
    elif special_tokens(text):
        raise ValueError('Aucun jeton brut autorisé dans la restauration JP -> FR.')
    raw = encode(text)
    if len(raw) > 240 or any(b in (254, 255) for b in raw):
        raise ValueError('Maximum 240 octets, sans terminateur.')
    if row['build_support'] == 'event_inline':
        capacity = row['length'] - 1
        if not text.strip() or len(raw) > capacity:
            raise ValueError(f'La fenêtre dispose de {capacity} octets avant le terminateur.')
        measured = widths(raw, rom, font)
        padded = widths(raw.ljust(capacity, b'\x11'), rom, font)
        if len(measured) > row['english'].count('\n') + 1 or any(w > 216 for w in padded):
            raise ValueError('Conserver le nombre de lignes d’origine au maximum, 216 px par ligne.')
        return raw, measured
    if not text.strip():
        raise ValueError('Texte vide.')
    measured = widths(raw, rom, font)
    if any(w > 216 for w in measured):
        raise ValueError('Largeur provisoire dépassée (216 px par ligne).')
    return raw, measured
