"""Package the verified Alpha54 editor and project, without ROMs."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

TOOL=Path('outputs/treasure_hunter_fr')
HERE=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('project',type=Path)
parser.add_argument('output',type=Path)
args=parser.parse_args()
project=json.loads(args.project.read_bytes())
audit=[r for r in project['assets'] if r['family']=='audit49']
if len(audit)!=115 or any(not r['french'] for r in audit):
    raise ValueError('Le projet Alpha54 ne contient pas les 115 champs renseignés.')
files={p.name:p for p in TOOL.glob('thg_*.py')}
for name in ('Lancer_editeur.cmd','audit_sources49.json','audit_choices50.json','audit_windows51.json',
             'audit_windows54.json','battle_banner_font.json','dialog_categories.json',
             'dialog_source_roots.json','jp_characters.json','observed_short_roots.json'):
    files[name]=TOOL/name
files['projet_fr.json']=args.project
for name in ('RAPPORT54.md','verification.json','editor_verification.json'):
    files[name]=HERE/name
with zipfile.ZipFile(args.output,'x',zipfile.ZIP_DEFLATED) as z:
    for name,p in sorted(files.items()):
        info=zipfile.ZipInfo('Atelier54/'+name,date_time=(2026,12,20,0,0,0))
        info.compress_type=zipfile.ZIP_DEFLATED
        z.writestr(info,p.read_bytes())
with zipfile.ZipFile(args.output) as z:
    if z.testzip() is not None or len(z.namelist())!=len(files):
        raise ValueError('Archive invalide')
    for name,p in files.items():
        if z.read('Atelier54/'+name)!=p.read_bytes():
            raise ValueError('Octets différents '+name)
print('ZIP',len(files),'fichiers SHA256',hashlib.sha256(args.output.read_bytes()).hexdigest())
