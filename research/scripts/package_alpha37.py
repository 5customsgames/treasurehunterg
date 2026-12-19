"""Empaqueteur alpha37 — livraison reproductible, à ne jamais relancer.

Construit Atelier_Treasure_Hunter_FR_alpha37.zip depuis les sources courantes.
Nouveautés alpha37 : vérification d'identité des bases ROM avant patch
(thg_bases.py : table des bases US/JP, SHA256+CRC32+checksum en-tête
0x7FDC-0x7FDD+taille) ; la compilation et la CLI refusent la base JP et toute
base non reconnue, sans contournement ; l'éditeur affiche l'identité au
chargement et coupe l'export pour JP/inconnu. Par-dessus alpha36 (NIV: à
deux-points, contour complet des libellés réglages), alpha35 (correctifs
HUD/menu) et alpha34 (IPS complet texte+cinéma, références EN, catégories
lieux). Mise à jour des documents client (etat_projet, LIRE_MOI,
notes_techniques), rapport de portée, manifeste SHA256, ZIP, puis contrôle
complet : reconstruction fraîche depuis la source (identique à la ROM/IPS
publiés), extraction dans un dossier propre, empreintes, reconstruction
IPS/ROM à l'octet près depuis le kit extrait.
Aucune ROM, sauvegarde, savestate, émulateur ni fichier temporaire dans le ZIP.
"""
from pathlib import Path
import hashlib, json, shutil, subprocess, sys, zipfile

BUILT = 'ed79bf402af26869338fdd5bfead6fc854bc4a935c293adca7e12a428c48fa97'
PATCH = '44f0237ef05062ee6f0e53fd362c62241b6c0ec859397748dcde1ddbe768e96a'
SRC = 'aa330a620d0091b82cccd22c2ac7580c8b78edae85a2f7076fafa918e697eb3b'
r = Path('outputs/treasure_hunter_fr')
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

# 0. Preuves d'entrée, absence d'artefacts alpha37, reconstruction fraîche.
assert sha('work/roms/en.sfc') == SRC, 'base anglaise inattendue'
vc = json.loads((r / 'verification_construction.json').read_text(encoding='utf-8'))
assert vc['built_sha256'] == BUILT and vc['patch_sha256'] == PATCH and vc['source_sha256'] == SRC, 'verification_construction incohérente'
d = json.loads((r / 'projet_fr.json').read_text(encoding='utf-8'))
assert d['bottom_bar_pv'] is True and list(d.keys())[-1] == 'bottom_bar_pv', 'drapeau/projet incohérent'
a = r / 'Atelier_Treasure_Hunter_FR_alpha37.zip'
folder = Path('work/package_check_alpha37')
assert not a.exists() and not folder.exists(), 'Do not rerun release mutations'
assert not (r / 'treasure_hunter_fr_alpha37.ips').exists() and not (r / 'treasure_hunter_fr_alpha37.build.json').exists(), 'artefacts alpha37 partiels'
assert not (r / 'verification_portee_alpha37.json').exists() and not (r / 'verification_paquet_alpha37.json').exists(), 'rapports alpha37 partiels'
assert not any(Path('work', n).exists() for n in ('verify37.ips', 'verify37.sfc', 'verify37.build.json',
               'package_alpha37_rebuilt.ips', 'package_alpha37_rebuilt.sfc', 'package_alpha37_rebuilt.build.json')), 'artefacts work alpha37 partiels'
# alpha37 ne consomme pas verify36.* : reconstruction fraîche depuis la source.
# La ROM reconstruite doit être identique à ED79BF40 ; si elle diffère, STOP.
subprocess.run([sys.executable, '-X', 'utf8', str(r / 'thg_project.py'), 'build', 'work/roms/en.sfc',
                str(r / 'projet_fr.json'), 'work/verify37.ips', '--rom-output', 'work/verify37.sfc'],
               check=True, stdout=subprocess.DEVNULL)
assert sha('work/verify37.ips') == PATCH, 'IPS reconstruit incohérent'
assert sha('work/verify37.sfc') == BUILT, 'ROM reconstruite différente de ED79BF40 — STOP'

# 1. Artefacts de build dans le dossier client.
shutil.copy2('work/verify37.ips', r / 'treasure_hunter_fr_alpha37.ips')
shutil.copy2('work/verify37.build.json', r / 'treasure_hunter_fr_alpha37.build.json')

# 2. Liste : manifeste courant − obsolètes alpha35 + nouveautés alpha37.
drop = {'treasure_hunter_fr_alpha35.ips', 'treasure_hunter_fr_alpha35.build.json'}
files = [n for n in json.loads((r / 'manifest_files.json').read_text(encoding='utf-8')).keys() if n not in drop]
for n in ['thg_bases.py', 'treasure_hunter_fr_alpha37.ips', 'treasure_hunter_fr_alpha37.build.json', 'verification_portee_alpha37.json']:
    if n not in files: files.append(n)
assert len(files) == len(set(files)), 'manifeste en doublon'
missing = [p.name for p in r.glob('thg_*.py') if p.name not in files]
assert not missing, f'modules thg_*.py absents du manifeste : {missing}'

# 3. État du projet.
p = r / 'etat_projet.json'; d = json.loads(p.read_text(encoding='utf-8'))
d.update(version='alpha 0.37', date_client='2026-12-19', built_rom_sha256=BUILT, total_french_drafts=3608)
d['alpha37'] = {
    'bases': "Identification des bases ROM avant patch (thg_bases.py : SHA256+CRC32+checksum en-tête 0x7FDC-0x7FDD+taille) ; US 41FF68C7/5B07 seule base compilable, JP 3CCEED49/23A8 reconnue puis refusée",
    'refus': "La compilation et la CLI refusent la base JP et toute base non reconnue, sans contournement ; éditeur : identité affichée au chargement, export désactivé pour JP/inconnu",
    'verifie': "check_editor 95 PASS ; check_project 44 PASS ; reconstruction fraîche depuis la source identique à ED79BF40/44F0237E ; kit extrait recompile à l'octet près",
    'non_verifie': 'écran inventaire non re-capturé (banque 0x3F8000 hérite du contour) ; crédits de fin en jeu ; tranche 3 des dialogues ; annonces N000/N001 ; bannières de lieux (consommateur non observé)',
}
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

# 4. LIRE_MOI.
p = r / 'LIRE_MOI.txt'; s = p.read_text(encoding='utf-8')
s = s.replace('ALPHA 0.36', 'ALPHA 0.37', 1)
s = s.replace('treasure_hunter_fr_alpha36.ips : patch COMPLET (texte + intro + crédits) de cette version de travail.',
              'treasure_hunter_fr_alpha37.ips : patch COMPLET (texte + intro + crédits) de cette version de travail.', 1)
assert s.splitlines()[0].endswith('ALPHA 0.37'), 'en-tête LIRE_MOI non mis à jour'
assert 'treasure_hunter_fr_alpha36.ips' not in s and 'treasure_hunter_fr_alpha37.ips : patch COMPLET' in s, 'référence IPS LIRE_MOI non mise à jour'
p.write_text(s, encoding='utf-8')

# 5. Notes techniques.
p = r / 'notes_techniques.txt'
p.write_text(p.read_text(encoding='utf-8') + (
    "\nAlpha37 : vérification d'identité des bases ROM avant patch (thg_bases.py : "
    'SHA256+CRC32+checksum en-tête 0x7FDC-0x7FDD+taille ; US 41FF68C7/5B07, '
    'JP 3CCEED49/23A8) ; refus explicite de la base JP et de toute base non '
    'reconnue à la compilation et au CLI, sans contournement. check_editor 95 PASS, '
    'check_project 44 PASS.\n'), encoding='utf-8')

# 6. Portée des rapports.
scope = {'version': 'alpha37', 'built_sha256': BUILT, 'patch_sha256': PATCH,
         'current_reports': {}, 'historical_or_prior_reports': {},
         'note': "Un rapport est courant si son empreinte SHA256 égale la ROM ED79BF40… ou l'IPS 44F0237E… ; verification_editeur.json est générique et toujours courant.",
         'limits': ['Credits de fin non captures en jeu', 'Tranche 3 des dialogues non relue',
                    'Annonces N000/N001 non recâblées', 'Bannières de lieux : consommateur non observé',
                    'Pas de playthrough complet ni de certification exhaustive']}

def sha_fields(node, prefix=''):
    out = {}
    if isinstance(node, dict):
        for k, v in node.items():
            key = f'{prefix}{k}'
            if isinstance(v, str) and 'sha256' in k: out[key] = v
            else: out.update(sha_fields(v, key + '.'))
    elif isinstance(node, list):
        for i, v in enumerate(node): out.update(sha_fields(v, f'{prefix}[{i}].'))
    return out

for n in files:
    if n.startswith('verification_') and n.endswith('.json') and n not in ('verification_portee_alpha37.json', 'verification_paquet_alpha37.json'):
        try: ident = sha_fields(json.loads((r / n).read_text(encoding='utf-8')))
        except Exception: continue
        cur = ({BUILT, PATCH} & set(ident.values())) or n == 'verification_editeur.json'
        scope['current_reports' if cur else 'historical_or_prior_reports'][n] = {
            'identification': ident,
            'scope': 'Current source checks' if cur else 'Earlier evidence only; not rerun on alpha37'}
(r / 'verification_portee_alpha37.json').write_text(json.dumps(scope, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

# 7. Manifeste SHA256 puis ZIP.
m = {n: sha(r / n) for n in files}
(r / 'manifest_files.json').write_text(json.dumps(m, indent=2) + '\n', encoding='utf-8')
with zipfile.ZipFile(a, 'w', zipfile.ZIP_DEFLATED) as z:
    for n in files + ['manifest_files.json']: z.write(r / n, n)

# 8. Contrôle complet.
with zipfile.ZipFile(a) as z:
    assert set(z.namelist()) == set(m) | {'manifest_files.json'}
    assert not any(Path(n).suffix.lower() in ('.sfc', '.smc', '.rom', '.srm', '.sav', '.state', '.exe', '.ttf', '.otf') for n in z.namelist())
    assert not any(n.endswith('/') for n in z.namelist()), 'dossier vide dans le ZIP'
    z.extractall(folder)
assert all(sha(folder / n) == v for n, v in m.items())
subprocess.run([sys.executable, '-X', 'utf8', str(folder / 'thg_project.py'), 'build', 'work/roms/en.sfc',
                str(folder / 'projet_fr.json'), 'work/package_alpha37_rebuilt.ips',
                '--rom-output', 'work/package_alpha37_rebuilt.sfc'], check=True, stdout=subprocess.DEVNULL)
assert Path('work/package_alpha37_rebuilt.ips').read_bytes() == (r / 'treasure_hunter_fr_alpha37.ips').read_bytes()
assert sha('work/package_alpha37_rebuilt.sfc') == BUILT

# 9. Rapport de paquet.
q = {'version': 'alpha37', 'payload_files': len(m),
     'checks': ['All extracted SHA256 hashes match', 'No ROM/save/emulator in archive',
                'Extracted toolkit reproduces published complete IPS and ROM byte-for-byte',
                'Fresh rebuild from source matches published IPS 44F0237E and ROM ED79BF40',
                'Base identity gate active: US accepted, JP/unknown refused before any patch (thg_bases.py)'],
     'zip_sha256': sha(a), 'built_rom_sha256': BUILT, 'ips_sha256': PATCH,
     'limits': 'Credits not verified in game; dialogue tranche 3 pending; place banners consumer unobserved; not full translation certification'}
(r / 'verification_paquet_alpha37.json').write_text(json.dumps(q, indent=2) + '\n', encoding='utf-8')
print('PASS alpha37 package', len(m), 'payload files', a.stat().st_size, 'bytes')
print('ZIP SHA256', sha(a).upper())