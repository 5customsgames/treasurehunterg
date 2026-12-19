#!/usr/bin/env python3
"""List plausible English event-text roots not yet present in the curated catalog.

This is a review aid, not an automatic extractor: 0x0F also occurs in non-text
payloads and dictionary fragments. Nothing is added to projet_fr.json by this
script. Each result must be checked against the event script and an in-game scene.

Usage:
  python audit_unlisted_event_text.py english.zip --japanese japanese.zip \
      --output audit_unindexed_event_text.json
"""
import argparse
import json
import re
from pathlib import Path
import sys
PROJECT_DIR = Path(__file__).resolve().parents[2] / 'outputs' / 'treasure_hunter_fr'
sys.path.insert(0, str(PROJECT_DIR))
from thg_codec import Decoder, load_rom, japanese_view, SOURCE_SHA256, JP_SHA256

COMMON_WORDS = set('a about after again all am an and are as at away back be because been before better but by can come could dad day do does dont down for from get go going good got had has have he her here him his how i if in into is it its just know like little look make me more my no not now of off on one only or other our out over people please really right said see she so some something take than that the their them then there these they think this time to too up us very want was way we well were what when where which who will with would yes you your youre'.split())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('english', help='ROM anglaise exacte ou ZIP')
    parser.add_argument('--japanese', required=True, help='ROM japonaise exacte ou ZIP')
    parser.add_argument('--output', default='audit_unindexed_event_text.json')
    args = parser.parse_args()
    _, us = load_rom(args.english)
    _, jp = load_rom(args.japanese, True)
    if len(us) != 0x400000 or len(jp) != 0x300000:
        raise ValueError('Tailles de ROM inattendues.')
    here = PROJECT_DIR
    manifest = json.loads((here / 'dialog_source_roots.json').read_text(encoding='utf-8'))
    if manifest.get('source_sha256') != SOURCE_SHA256:
        raise ValueError('Manifeste incompatible avec la ROM anglaise.')
    known = set(manifest.get('offsets', []))
    decoder = Decoder(us)
    kanji_path = here / 'jp_characters.json'
    kanji = json.loads(kanji_path.read_text(encoding='utf-8')).get('characters', {}) if kanji_path.exists() else {}
    rows = []
    for event in range(0x300000):
        if us[event] != 0x0f:
            continue
        start = event + 1
        if start in known or jp[event] != 0x0f:
            continue
        try:
            decoded = decoder.decode(start, limit=768)
            jp_text, jp_length = japanese_view(jp, start, kanji, limit=768)
        except (ValueError, KeyError, IndexError):
            continue
        english = decoded['text']
        plain = re.sub(r'<[^>]+>', '', english)
        alpha = sum(ch.isalpha() for ch in plain)
        ratio = alpha / max(1, len(plain.strip()))
        words = re.findall(r"[A-Za-z']+", re.sub(r'<[^>]+>', ' ', english))
        common = sum(word.lower().strip("'") in COMMON_WORDS for word in words)
        ascii_ratio = sum(ch.isascii() for ch in plain) / max(1, len(plain.strip()))
        jp_plain = re.sub(r'<[^>]+>', '', jp_text)
        jp_chars = sum(('\u3040' <= ch <= '\u30ff') or ('\u4e00' <= ch <= '\u9fff') for ch in jp_plain)
        if decoded['opaque'] or decoded['terminator'] not in (0xfe, 0xff):
            continue
        if alpha < 8 or len(plain) > 400 or ratio < 0.55 or ascii_ratio < 0.92 or jp_chars < 3:
            continue
        if len(words) >= 3 and common < 2:
            continue
        if len(words) == 2 and common < 1:
            continue
        if len(words) < 2:
            continue
        rows.append({
            'id': f'D{start:06X}', 'offset': start, 'length': decoded['length'],
            'terminator': f"{decoded['terminator']:02X}", 'english': english,
            'japanese': jp_text, 'raw_hex': us[start:start + decoded['length']].hex(),
            'jp_raw_hex': jp[start:start + jp_length].hex(),
            'confidence': 'unreviewed_candidate',
            'review_required': 'Vérifier le script événementiel, le contexte japonais et une capture en jeu avant ajout.'
        })
    rows.sort(key=lambda row: row['offset'])
    disjoint = []
    for row in rows:
        if disjoint and row['offset'] < disjoint[-1]['offset'] + disjoint[-1]['length']:
            continue
        disjoint.append(row)
    result = {
        'source_sha256': SOURCE_SHA256, 'japanese_sha256': JP_SHA256,
        'method': 'Scan 0F + décodage anglais + alignement japonais au même offset ; filtre de lisibilité seulement.',
        'automatic_import': False,
        'warning': 'Les résultats sont des candidats non validés, pas des dialogues garantis. Le 0F peut apparaître dans des données binaires ou des fragments.',
        'candidate_count': len(disjoint), 'candidates': disjoint,
    }
    Path(args.output).write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f"{len(disjoint)} candidats non indexés écrits dans {args.output}; aucun n'a été ajouté automatiquement au projet.")


if __name__ == '__main__':
    main()
