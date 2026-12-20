"""Package the verified Alpha 56 editor and project, without ROMs."""
import argparse, hashlib, json, zipfile
from pathlib import Path

TOOL = Path('outputs/treasure_hunter_fr')
HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('project', type=Path)
parser.add_argument('output', type=Path)
args = parser.parse_args()
project = json.loads(args.project.read_bytes())
for fam, count in (('audit49', 115), ('audit55', 147), ('audit56', 7)):
    items = [r for r in project['assets'] if r['family'] == fam]
    if len(items) != count or any(not r['french'] for r in items):
        raise ValueError(f'Alpha56: {fam} incomplet ({len(items)}/{count})')
files = {p.name: p for p in TOOL.glob('thg_*.py')}
for name in (
    'Lancer_editeur.cmd', 'audit_sources49.json', 'audit_choices50.json',
    'audit_windows51.json', 'audit_windows54.json', 'audit_windows55.json', 'audit_windows56.json',
    'battle_banner_font.json', 'dialog_categories.json',
    'dialog_source_roots.json', 'jp_characters.json', 'observed_short_roots.json',
):
    files[name] = TOOL / name
files['projet_fr.json'] = args.project
for name in ('RAPPORT56.md', 'verification.json'):
    files[name] = HERE / name
with zipfile.ZipFile(args.output, 'w', zipfile.ZIP_DEFLATED) as z:
    for name, p in sorted(files.items()):
        info = zipfile.ZipInfo('Atelier56/' + name, date_time=(2026, 12, 20, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        z.writestr(info, p.read_bytes())
with zipfile.ZipFile(args.output) as z:
    assert z.testzip() is None and len(z.namelist()) == len(files)
    for name, p in files.items():
        assert z.read('Atelier56/' + name) == p.read_bytes()
print('ZIP', len(files), 'fichiers SHA256', hashlib.sha256(args.output.read_bytes()).hexdigest())
