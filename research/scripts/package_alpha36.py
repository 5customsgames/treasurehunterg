"""Empaqueteur alpha36 — livraison reproductible, à ne jamais relancer.

Construit Atelier_Treasure_Hunter_FR_alpha36.zip depuis les sources courantes.
Nouveautés alpha36 : « NIV: » avec deux-points et colonne d'ombre gauche
complète sur les libellés repeints de l'écran réglages (layout démarré en
colonne 1 comme le natif), par-dessus alpha35 (correctifs HUD/menu, E
fantômes réglages) et alpha34 (IPS complet texte+cinéma, références EN,
catégories lieux en jeu éditables avec drapeau).
Mise à jour des documents client (etat_projet, LIRE_MOI, notes_techniques),
rapport de portée, manifeste SHA256, ZIP, puis contrôle complet : extraction
dans un dossier propre, empreintes, reconstruction IPS/ROM à l'octet près
depuis le kit extrait.
Aucune ROM, sauvegarde, savestate, émulateur ni fichier temporaire dans le ZIP.
"""
from pathlib import Path
import hashlib, json, shutil, subprocess, sys, zipfile

BUILT = 'ed79bf402af26869338fdd5bfead6fc854bc4a935c293adca7e12a428c48fa97'
PATCH = '44f0237ef05062ee6f0e53fd362c62241b6c0ec859397748dcde1ddbe768e96a'
SRC = 'aa330a620d0091b82cccd22c2ac7580c8b78edae85a2f7076fafa918e697eb3b'
r = Path('outputs/treasure_hunter_fr')
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

# 0. Preuves d'entrée.
assert sha('work/roms/en.sfc') == SRC, 'base anglaise inattendue'
assert sha('work/verify36.ips') == PATCH and sha('work/verify36.sfc') == BUILT, 'build de vérification incohérent'
vc = json.loads((r / 'verification_construction.json').read_text(encoding='utf-8'))
assert vc['built_sha256'] == BUILT and vc['patch_sha256'] == PATCH and vc['source_sha256'] == SRC, 'verification_construction incohérente'
d = json.loads((r / 'projet_fr.json').read_text(encoding='utf-8'))
assert d['bottom_bar_pv'] is True and list(d.keys())[-1] == 'bottom_bar_pv', 'drapeau/projet incohérent'
a = r / 'Atelier_Treasure_Hunter_FR_alpha36.zip'
folder = Path('work/package_check_alpha36')
assert not a.exists() and not folder.exists(), 'Do not rerun release mutations'

# 1. Artefacts de build dans le dossier client.
shutil.copy2('work/verify36.ips', r / 'treasure_hunter_fr_alpha36.ips')
shutil.copy2('work/verify36.build.json', r / 'treasure_hunter_fr_alpha36.build.json')

# 2. Liste : manifeste courant − obsolètes alpha34 + nouveautés alpha36.
drop = {'treasure_hunter_fr_alpha34.ips', 'treasure_hunter_fr_alpha34.build.json'}
files = [n for n in json.loads((r / 'manifest_files.json').read_text(encoding='utf-8')).keys() if n not in drop]
for n in ['thg_places_banners.py', 'treasure_hunter_fr_alpha36.ips', 'treasure_hunter_fr_alpha36.build.json', 'verification_portee_alpha36.json']:
    if n not in files: files.append(n)
assert len(files) == len(set(files)), 'manifeste en doublon'
missing = [p.name for p in r.glob('thg_*.py') if p.name not in files]
assert not missing, f'modules thg_*.py absents du manifeste : {missing}'

# 3. État du projet.
p = r / 'etat_projet.json'; d = json.loads(p.read_text(encoding='utf-8'))
d.update(version='alpha 0.36', date_client='2026-12-19', built_rom_sha256=BUILT, total_french_drafts=3608)
d['alpha36'] = {
    'hud': "NIV: avec deux-points (px 14-15), tableau aligné, carré noir absent ; VITESSE:/CRITIQUE:/ESQUIVE: conservés",
    'menu': "Contour gauche complet sur les libellés repeints de l'écran réglages (layout démarre le curseur en colonne 1 comme le natif) ; ombre droite élaguée comme le natif",
    'verifie': "Captures Mesen lues par l'architecte sur build frais ED79BF40 (réglages zoom x4 + HUD) ; check_editor 87 PASS ; check_project PASS ; reconstruction octet près depuis le kit extrait",
    'non_verifie': 'écran inventaire non re-capturé (banque 0x3F8000 hérite du contour) ; crédits de fin en jeu ; tranche 3 des dialogues ; annonces N000/N001 ; bannières de lieux (consommateur non observé)',
}
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

# 4. LIRE_MOI.
p = r / 'LIRE_MOI.txt'; s = p.read_text(encoding='utf-8')
s = s.replace('ALPHA 0.35', 'ALPHA 0.36', 1)
s = s.replace('treasure_hunter_fr_alpha35.ips : patch COMPLET (texte + intro + crédits) de cette version de travail.',
              'treasure_hunter_fr_alpha36.ips : patch COMPLET (texte + intro + crédits) de cette version de travail.', 1)
s += ('\nALPHA 0.36 — DEUX-POINTS NIV ET CONTOUR COMPLET DES LIBELLÉS\n'
      "Le panneau de statut affiche « NIV: » avec deux-points, comme les autres libellés.\n"
      "Sur l'écran réglages, les mots repeints (CURSEUR, COMBAT, TOUCHES, MENU, DÉBUT,\n"
      "BASE…) regagnent la colonne d'ombre gauche que le tracé précédent omettait ; le\n"
      "rendu suit désormais le natif (curseur démarré en colonne 1, ombre droite élaguée).\n"
      "Ce paquet remplace alpha35 ; l'IPS reste complet (texte + intro + crédits) et\n"
      "compilable depuis l'atelier.\n")
p.write_text(s, encoding='utf-8')

# 5. Notes techniques.
p = r / 'notes_techniques.txt'
p.write_text(p.read_text(encoding='utf-8') + (
    '\nAlpha36 : H000 = « NIV: » (deux-points px 14-15) ; thg_interface.layout curseur démarré en\n'
    "colonne 1 comme le natif → colonne d'ombre gauche complète sur les libellés repeints de\n"
    "l'écran réglages, ombre droite élaguée comme le natif. Banque 0x3F8000 (commandes\n"
    "d'inventaire, même ui.layout) hérite du contour, largeurs validées au build. Preuves\n"
    "natives : captures réglages zoom x4 + HUD lues par l'architecte sur ED79BF40.\n"
    "check_editor 87 PASS, check_project PASS.\n"), encoding='utf-8')

# 6. Portée des rapports.
scope = {'version': 'alpha36', 'built_sha256': BUILT, 'patch_sha256': PATCH,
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
    if n.startswith('verification_') and n.endswith('.json') and n not in ('verification_portee_alpha36.json', 'verification_paquet_alpha36.json'):
        try: ident = sha_fields(json.loads((r / n).read_text(encoding='utf-8')))
        except Exception: continue
        cur = ({BUILT, PATCH} & set(ident.values())) or n == 'verification_editeur.json'
        scope['current_reports' if cur else 'historical_or_prior_reports'][n] = {
            'identification': ident,
            'scope': 'Current source checks' if cur else 'Earlier evidence only; not rerun on alpha36'}
(r / 'verification_portee_alpha36.json').write_text(json.dumps(scope, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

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
                str(folder / 'projet_fr.json'), 'work/package_alpha36_rebuilt.ips',
                '--rom-output', 'work/package_alpha36_rebuilt.sfc'], check=True, stdout=subprocess.DEVNULL)
assert Path('work/package_alpha36_rebuilt.ips').read_bytes() == (r / 'treasure_hunter_fr_alpha36.ips').read_bytes()
assert sha('work/package_alpha36_rebuilt.sfc') == BUILT

# 9. Rapport de paquet.
q = {'version': 'alpha36', 'payload_files': len(m),
     'checks': ['All extracted SHA256 hashes match', 'No ROM/save/emulator in archive',
                'Extracted toolkit reproduces published complete IPS and ROM byte-for-byte',
                'HUD/menu visual fixes verified natively on the rebuilt ROM (captures read by architect)'],
     'zip_sha256': sha(a), 'built_rom_sha256': BUILT, 'ips_sha256': PATCH,
     'limits': 'Credits not verified in game; dialogue tranche 3 pending; place banners consumer unobserved; not full translation certification'}
(r / 'verification_paquet_alpha36.json').write_text(json.dumps(q, indent=2) + '\n', encoding='utf-8')
print('PASS alpha36 package', len(m), 'payload files', a.stat().st_size, 'bytes')
print('ZIP SHA256', sha(a).upper())