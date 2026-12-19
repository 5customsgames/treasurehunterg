"""Empaqueteur alpha34 — livraison reproductible, à ne jamais relancer.

Construit Atelier_Treasure_Hunter_FR_alpha34.zip depuis les sources courantes.
Nouveautés alpha34 : IPS ÉDITEUR COMPLET (texte + intro + crédits via thg_cine.py,
ROM reconstruite identique à l'octet près à thg_alpha33.sfc 4da69526…, IPS
32db3c7a…) et références anglaises intro/crédits dans l'éditeur (onglet « Anglais »).
Remplace le paquet alpha33 (IPS texte seul, pas de références EN cinéma).
Mise à jour des documents client (etat_projet, LIRE_MOI, notes_techniques),
rapport de portée, manifeste SHA256, ZIP, puis contrôle complet : extraction
dans un dossier propre, empreintes, reconstruction IPS/ROM à l'octet près
depuis le kit extrait.
Aucune ROM, sauvegarde, savestate, émulateur ni fichier temporaire dans le ZIP.
"""
from pathlib import Path
import hashlib, json, shutil, subprocess, sys, zipfile

BUILT = '4da695268f0882b394d755edf091d0d09f3d3bbae752051b4a64507915b55851'
PATCH = '32db3c7aca6015e64ccbe5597fbfeb56ba49b3badf1fe905cc118c233ce39bbc'
SRC = 'aa330a620d0091b82cccd22c2ac7580c8b78edae85a2f7076fafa918e697eb3b'
r = Path('outputs/treasure_hunter_fr')
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

# 0. Preuves d'entrée.
assert sha('work/roms/en.sfc') == SRC, 'base anglaise inattendue'
assert sha('work/verify34.ips') == PATCH and sha('work/verify34.sfc') == BUILT, 'build de vérification incohérent'
vc = json.loads((r / 'verification_construction.json').read_text(encoding='utf-8'))
assert vc['built_sha256'] == BUILT and vc['patch_sha256'] == PATCH and vc['source_sha256'] == SRC, 'verification_construction incohérente'
d = json.loads((r / 'projet_fr.json').read_text(encoding='utf-8'))
assert d['bottom_bar_pv'] is True and list(d.keys())[-1] == 'bottom_bar_pv', 'drapeau/projet incohérent'
assert 'en' in d['credits'] and 'en' in d['intro'], 'références EN cinéma absentes'
a = r / 'Atelier_Treasure_Hunter_FR_alpha34.zip'
folder = Path('work/package_check_alpha34')
assert not a.exists() and not folder.exists(), 'Do not rerun release mutations'

# 1. Artefacts de build dans le dossier client.
shutil.copy2('work/verify34.ips', r / 'treasure_hunter_fr_alpha34.ips')
shutil.copy2('work/verify34.build.json', r / 'treasure_hunter_fr_alpha34.build.json')

# 2. Liste : manifeste courant − obsolètes alpha33 + nouveautés alpha34.
drop = {'treasure_hunter_fr_alpha33.ips', 'treasure_hunter_fr_alpha33.build.json',
        'intro_cine_fr_v4.ips', 'credits_cine_fr_v1.ips', 'merge_patch_alpha33.py'}
files = [n for n in json.loads((r / 'manifest_files.json').read_text(encoding='utf-8')).keys() if n not in drop]
for n in ['thg_cine.py', 'treasure_hunter_fr_alpha34.ips', 'treasure_hunter_fr_alpha34.build.json', 'verification_portee_alpha34.json']:
    if n not in files: files.append(n)
assert len(files) == len(set(files)), 'manifeste en doublon'
missing = [p.name for p in r.glob('thg_*.py') if p.name not in files]
assert not missing, f'modules thg_*.py absents du manifeste : {missing}'

# 3. État du projet.
p = r / 'etat_projet.json'; d = json.loads(p.read_text(encoding='utf-8'))
d.update(version='alpha 0.34', date_client='2026-12-19', built_rom_sha256=BUILT, total_french_drafts=3608)
d['alpha34'] = {
    'ips_complet': "L'IPS compilé par l'éditeur inclut désormais le texte ET le cinéma (intro v4, crédits v1) via thg_cine.py ; ROM reconstruite identique à thg_alpha33.sfc (4da69526…)",
    'en_reference': "Références anglaises des lignes intro/crédits dans projet_fr.json (sections credits.en / intro.en) et affichées dans l'éditeur (onglet « Anglais »)",
    'verifie': "ROM reconstruite == 4da69526 à l'octet près ; IPS = union des trois IPS historiques ; check_editor 80 PASS ; check_project 34 PASS ; reconstruction octet près depuis le kit extrait",
    'non_verifie': 'crédits de fin en jeu (fin de partie non atteinte) ; dialogues/menu en jeu ; tranche 3 des dialogues (1780-2670) pas encore relue ; annonces N000/N001 non recâblées',
}
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

# 4. LIRE_MOI.
p = r / 'LIRE_MOI.txt'; s = p.read_text(encoding='utf-8')
s = s.replace('ALPHA 0.33', 'ALPHA 0.34', 1)
s = s.replace('treasure_hunter_fr_alpha33.ips : patch texte de cette version de travail.',
              'treasure_hunter_fr_alpha34.ips : patch COMPLET (texte + intro + crédits) de cette version de travail.', 1)
s += ('\nALPHA 0.34 — IPS COMPLET DEPUIS L\'ÉDITEUR ET RÉFÉRENCES ANGLAISES CINÉMA\n'
      "L'IPS compilé depuis l'atelier couvre désormais tout le jeu : texte, intro et crédits de\n"
      "fin (module thg_cine.py, zones cinéma déclarées et confinées). La ROM reconstruite est\n"
      "identique à l'octet près à la ROM alpha33 validée en émulateur (4da69526…). L'éditeur\n"
      "affiche en plus le texte anglais d'origine des lignes d'intro et de crédits (onglet\n"
      "« Anglais » en lecture seule), pour traduire avec la source sous les yeux. Ce paquet\n"
      "remplace alpha33 (dont l'IPS ne couvrait que le texte). Non testé : crédits de fin en\n"
      "jeu, dialogues/menu en jeu sur cette version, tranche 3 des dialogues.\n")
p.write_text(s, encoding='utf-8')

# 5. Notes techniques.
p = r / 'notes_techniques.txt'
p.write_text(p.read_text(encoding='utf-8') + (
    '\nAlpha34 : thg_cine.py — apply_intro/apply_credits/apply_cinema portees des scripts standalone ;\n'
    "build_project les applique apres la somme de controle, zones dans allowed_write_spans, report\n"
    "'cinema'. IPS complet 32db3c7a (22328 enregistrements, 247787 octets), ROM 4da69526 =\n"
    "thg_alpha33.sfc. References EN : projet_fr.json credits.en/intro.en (decodage tilemap idx3 +\n"
    "transcription idx4), onglet « Anglais » dans l'editeur. check_editor 80 PASS, check_project\n"
    "34 PASS (check somme adapte au cinema). Paquet alpha34 remplace alpha33.\n"), encoding='utf-8')

# 6. Portée des rapports.
scope = {'version': 'alpha34', 'built_sha256': BUILT, 'patch_sha256': PATCH,
         'current_reports': {}, 'historical_or_prior_reports': {},
         'note': "Un rapport est courant si son empreinte SHA256 égale la ROM complète 4da69526… ou l'IPS 32db3c7a… ; verification_editeur.json est générique et toujours courant.",
         'limits': ['Credits de fin non captures en jeu', 'Dialogues/menu en jeu non captures',
                    'Tranche 3 des dialogues (1780-2670) non relue', 'Annonces N000/N001 non recâblées',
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
    if n.startswith('verification_') and n.endswith('.json') and n not in ('verification_portee_alpha34.json', 'verification_paquet_alpha34.json'):
        try: ident = sha_fields(json.loads((r / n).read_text(encoding='utf-8')))
        except Exception: continue
        cur = ({BUILT, PATCH} & set(ident.values())) or n == 'verification_editeur.json'
        scope['current_reports' if cur else 'historical_or_prior_reports'][n] = {
            'identification': ident,
            'scope': 'Current source checks' if cur else 'Earlier evidence only; not rerun on alpha34'}
(r / 'verification_portee_alpha34.json').write_text(json.dumps(scope, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

# 7. Manifeste SHA256 puis ZIP.
m = {n: sha(r / n) for n in files}
(r / 'manifest_files.json').write_text(json.dumps(m, indent=2) + '\n', encoding='utf-8')
with zipfile.ZipFile(a, 'w', zipfile.ZIP_DEFLATED) as z:
    for n in files + ['manifest_files.json']: z.write(r / n, n)

# 8. Contrôle complet.
with zipfile.ZipFile(a) as z:
    assert set(z.namelist()) == set(m) | {'manifest_files.json'}
    assert not any(Path(n).suffix.lower() in ('.sfc', '.smc', '.rom', '.srm', '.sav', '.state', '.exe', '.ttf', '.otf') for n in z.namelist())
    z.extractall(folder)
assert all(sha(folder / n) == v for n, v in m.items())
subprocess.run([sys.executable, '-X', 'utf8', str(folder / 'thg_project.py'), 'build', 'work/roms/en.sfc',
                str(folder / 'projet_fr.json'), 'work/package_alpha34_rebuilt.ips',
                '--rom-output', 'work/package_alpha34_rebuilt.sfc'], check=True, stdout=subprocess.DEVNULL)
assert Path('work/package_alpha34_rebuilt.ips').read_bytes() == (r / 'treasure_hunter_fr_alpha34.ips').read_bytes()
assert sha('work/package_alpha34_rebuilt.sfc') == BUILT

# 9. Rapport de paquet.
q = {'version': 'alpha34', 'payload_files': len(m),
     'checks': ['All extracted SHA256 hashes match', 'No ROM/save/emulator in archive',
                'Extracted toolkit reproduces published complete IPS and ROM byte-for-byte',
                'Complete IPS covers text+intro+credits (union of the three historical IPS)',
                'Intro verified natively in Mesen on the rebuilt ROM (identical bytes)'],
     'zip_sha256': sha(a), 'built_rom_sha256': BUILT, 'ips_sha256': PATCH,
     'limits': 'Credits not verified in game; dialogue tranche 3 pending; not full translation certification'}
(r / 'verification_paquet_alpha34.json').write_text(json.dumps(q, indent=2) + '\n', encoding='utf-8')
print('PASS alpha34 package', len(m), 'payload files', a.stat().st_size, 'bytes')
print('ZIP SHA256', sha(a).upper())