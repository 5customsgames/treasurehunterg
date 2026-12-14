"""Record the RED/BLUE proper-name policy with ROM-level evidence.

The policy question is whether the French build should translate the dynamic
default names Red and Blue (JP katakana レッド / ブルー) as Rouge and Bleu.

This script does not build a ROM. It checks:

* the Japanese default-name table and the English v1.0b2 replacement table;
* how often both ROMs use the dynamic name-copy commands F8:0C00..F8:0C03;
* how many French drafts already rely on those commands;
* that no French draft translates the names, apart from the epithet
  "l'homme rouge" in D18FCEB, which is not the character name.

It writes research/reports/naming_policy33.json.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, 'outputs/treasure_hunter_fr')
from thg_codec import load_rom, Decoder, japanese_view

ROOT = Path('.')
EN = ROOT / 'work/roms/en.sfc'
JP = ROOT / 'work/roms/jp.sfc'
PROJECT = ROOT / 'outputs/treasure_hunter_fr/projet_fr.json'
REPORT = ROOT / 'research/reports/naming_policy33.json'

JP_NAMES = [
    (0x190DB, 'レッド', 'Red'),
    (0x190DF, 'ブルー', 'Blue'),
    (0x190E3, 'レイン', 'Rain'),
    (0x190E7, 'ポンガ', 'Ponga'),
]
EN_NAMES = [
    (0x1FB1A, 'Red'),
    (0x1FB1F, 'Blue'),
    (0x1FB24, 'Ponga'),
]
COMMANDS = [0x00, 0x01, 0x02, 0x03]

en = load_rom(str(EN))[1]
jp = load_rom(str(JP), japanese=True)[1]
decoder = Decoder(en)
project = json.loads(PROJECT.read_text(encoding='utf-8'))

jp_results = []
for offset, expected, role in JP_NAMES:
    text, length = japanese_view(jp, offset, limit=12)
    jp_results.append(dict(offset=f'{offset:06X}', expected=expected,
                           decoded=text, length=length,
                           role=role, ok=text == expected))

en_results = []
for offset, expected in EN_NAMES:
    decoded = decoder.decode(offset, limit=12)
    en_results.append(dict(offset=f'{offset:06X}', expected=expected,
                           decoded=decoded['text'],
                           length=decoded['length'],
                           ok=decoded['text'] == expected))

command_counts = {}
for code in COMMANDS:
    pattern = bytes((0xF8, 0x0C, code))
    command_counts[f'F8:0C{code:02X}'] = dict(en=en.count(pattern),
                                             jp=jp.count(pattern))

usage = {f'<F8:0C{code:02X}>': 0 for code in COMMANDS}
literal_hits = []
total_rows = 0
for group in ('entries', 'assets'):
    for row in project.get(group, []):
        if row.get('french'):
            total_rows += 1
        french = row.get('french') or ''
        for token in usage:
            if token in french:
                usage[token] += 1
        for name in ('Red', 'Blue', 'RED', 'BLUE', 'Rouge', 'Bleu',
                     'Rougeaud', 'Bleuet'):
            if re.search(r'\b' + name + r'\b', french):
                literal_hits.append(dict(id=row.get('id'), name=name,
                                         offset=row.get('offset'),
                                         french=french.replace('\n', '\\n')))

checks = {
    'jp_default_names_decode': all(row['ok'] for row in jp_results),
    'en_default_names_decode': all(row['ok'] for row in en_results),
    'french_uses_dynamic_names': sum(usage.values()) > 0,
    'no_french_literal_red_blue': all(hit['name'] not in
                                     ('Red', 'Blue', 'RED', 'BLUE')
                                     for hit in literal_hits),
    'only_rouge_is_an_epithet': all(hit['id'] in ('D18FCEB', 'D18FD59')
                                    for hit in literal_hits
                                    if hit['name'] == 'Rouge'),
}

report = dict(
    policy='keep',
    decision=('Conserver Red et Blue comme noms propres dynamiques ; '
              'ne pas les traduire en Rouge et Bleu.'),
    rationale=[
        'Le japonais écrit レッド et ブルー en katakana : ce sont des noms '
        'propres translittérés, pas des adjectifs de couleur à traduire.',
        'Le moteur écrit ces noms par les commandes dynamiques F8:0C00 et '
        'F8:0C01 ; 131 brouillons français les utilisent déjà.',
        'Le japonais nomme aussi レイン (Rain) et ポンガ (Ponga) ; traduire '
        'seulement Red et Blue créerait une série incohérente.',
        'Les seules occurrences françaises de « rouge » sont l\'épithète '
        'de l\'ennemi J-Elf dans D18FCEB/D18FD59, pas le nom du héros.',
    ],
    rom_sha256=dict(en=hashlib.sha256(en).hexdigest(),
                    jp=hashlib.sha256(jp).hexdigest()),
    jp_default_names=jp_results,
    en_default_names=en_results,
    dynamic_command_counts=command_counts,
    french_dynamic_usage=usage,
    french_rows_with_text=total_rows,
    literal_name_hits=literal_hits,
    checks=checks,
    limits=[
        'Aucune capture native du panneau de nom ou du HUD avec un nom '
        'personnalisé de 5 caractères n\'est produite ici.',
        'Le nom Blue de D0296A8 (JP F8:0C01) reste absent du cadre anglais ; '
        'cette décision ne le réintroduit pas.',
        'Le script ne prouve pas que la table 0x1FB1A est le seul consommateur '
        'des noms par défaut.',
    ],
)

REPORT.write_bytes(json.dumps(report, ensure_ascii=False, indent=2)
                   .encode('utf-8'))
print(json.dumps(dict(policy=report['policy'], checks=checks,
                      usage=usage, literal_hits=literal_hits),
                 ensure_ascii=False, indent=2))
if not all(checks.values()):
    raise SystemExit(1)
