"""Empaqueteur alpha35 — livraison reproductible, à ne jamais relancer.

Construit Atelier_Treasure_Hunter_FR_alpha35.zip depuis les sources courantes.
Nouveautés alpha35 : correctifs visuels HUD et menu (carré noir après NIV
éliminé, deux-points alignés sur VITESSE:/CRITIQUE:/ESQUIVE:, E fantômes de
l'écran réglages éliminés) par-dessus alpha34 (IPS complet texte+cinéma,
références EN intro/crédits, catégories lieux en jeu éditables avec drapeau).
Mise à jour des documents client (etat_projet, LIRE_MOI, notes_techniques),
rapport de portée, manifeste SHA256, ZIP, puis contrôle complet : extraction
dans un dossier propre, empreintes, reconstruction IPS/ROM à l'octet près
depuis le kit extrait.
Aucune ROM, sauvegarde, savestate, émulateur ni fichier temporaire dans le ZIP.
"""
from pathlib import Path
import hashlib, json, shutil, subprocess, sys, zipfile

BUILT = '88c94aec7ae418ba2a7ece0646b7bdf3eecf6793bd474801af99b27be5d58a44'
PATCH = '24ba1253da90fb7eb3f06f13c071a941aaa0884769cf293c89a2af64e5a13387'
SRC = 'aa330a620d0091b82cccd22c2ac7580c8b78edae85a2f7076fafa918e697eb3b'
r = Path('outputs/treasure_hunter_fr')
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

# 0. Preuves d'entrée.
assert sha('work/roms/en.sfc') == SRC, 'base anglaise inattendue'
assert sha('work/verify35.ips') == PATCH and sha('work/verify35.sfc') == BUILT, 'build de vérification incohérent'
vc = json.loads((r / 'verification_construction.json').read_text(encoding='utf-8'))
assert vc['built_sha256'] == BUILT and vc['patch_sha256'] == PATCH and vc['source_sha256'] == SRC, 'verification_construction incohérente'
d = json.loads((r / 'projet_fr.json').read_text(encoding='utf-8'))
assert d['bottom_bar_pv'] is True and list(d.keys())[-1] == 'bottom_bar_pv', 'drapeau/projet incohérent'
a = r / 'Atelier_Treasure_Hunter_FR_alpha35.zip'
folder = Path('work/package_check_alpha35')
assert not a.exists() and not folder.exists(), 'Do not rerun release mutations'

# 1. Artefacts de build dans le dossier client.
shutil.copy2('work/verify35.ips', r / 'treasure_hunter_fr_alpha35.ips')
shutil.copy2('work/verify35.build.json', r / 'treasure_hunter_fr_alpha35.build.json')

# 2. Liste : manifeste courant − obsolètes alpha34 + nouveautés alpha35.
drop = {'treasure_hunter_fr_alpha34.ips', 'treasure_hunter_fr_alpha34.build.json'}
files = [n for n in json.loads((r / 'manifest_files.json').read_text(encoding='utf-8')).keys() if n not in drop]
for n in ['thg_places_banners.py', 'treasure_hunter_fr_alpha35.ips', 'treasure_hunter_fr_alpha35.build.json', 'verification_portee_alpha35.json']:
    if n not in files: files.append(n)
assert len(files) == len(set(files)), 'manifeste en doublon'
missing = [p.name for p in r.glob('thg_*.py') if p.name not in files]
assert not missing, f'modules thg_*.py absents du manifeste : {missing}'

# 3. État du projet.
p = r / 'etat_projet.json'; d = json.loads(p.read_text(encoding='utf-8'))
d.update(version='alpha 0.35', date_client='2026-12-19', built_rom_sha256=BUILT, total_french_drafts=3608)
d['alpha35'] = {
    'hud': "Carré noir après NIV éliminé (fond des tuiles recâblées en index 1) ; VITESSE:/CRITIQUE:/ESQUIVE: deux-points peints, colonnes droites alignées (valeurs en colonne 14)",
    'menu': "E fantômes de l'écran réglages éliminés (FAIBLE repeint en 0x19D, tuile vierge 0x1B0 remise à zéro) ; contour « manquant » du menu : non reproduit, style gris natif identique en anglais",
    'verifie': "Captures Mesen lues par l'architecte sur build frais 88C94AEC (panneau de statut + écran réglages) ; check_editor 87 PASS ; check_project PASS ; reconstruction octet près depuis le kit extrait",
    'non_verifie': 'crédits de fin en jeu ; tranche 3 des dialogues (1780-2670) ; annonces N000/N001 ; bannières de lieux (consommateur non observé)',
}
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

# 4. LIRE_MOI.
p = r / 'LIRE_MOI.txt'; s = p.read_text(encoding='utf-8')
s = s.replace('ALPHA 0.34', 'ALPHA 0.35', 1)
s = s.replace('treasure_hunter_fr_alpha34.ips : patch COMPLET (texte + intro + crédits) de cette version de travail.',
              'treasure_hunter_fr_alpha35.ips : patch COMPLET (texte + intro + crédits) de cette version de travail.', 1)
s += ('\nALPHA 0.35 — CORRECTIFS VISUELS HUD ET MENU\n'
      "Le panneau de statut ne présente plus de carré noir après « NIV » ; les libellés\n"
      "VITESSE:, CRITIQUE: et ESQUIVE: portent leur deux-points et s'alignent avec la\n"
      "colonne ATTAQUE:. Les « E » fantômes de l'écran réglages ont disparu (la tuile de\n"
      "remissage vierge 0x1B0 n'est plus peinte par FAIBLE). Le contour « manquant » sur\n"
      "certaines lettres du menu n'est pas un bug : le texte anglais original affiche le\n"
      "même style gris sans contour. Ce paquet remplace alpha34 ; l'IPS reste complet\n"
      "(texte + intro + crédits) et compilable depuis l'atelier.\n")
p.write_text(s, encoding='utf-8')

# 5. Notes techniques.
p = r / 'notes_techniques.txt'
p.write_text(p.read_text(encoding='utf-8') + (
    '\nAlpha35 : thg_hud_status.py — fond des tuiles recâblées peint en index 1 (le moteur ne\n'
    "recolorise que les tuiles gérées 0x102-0x10F/0x120-0x1FF ; index 0 = carré noir sur\n"
    "0x101/0x110-0x11F) ; deux-points sur les six libellés, libellés droits finissant en\n"
    "colonne 13 ; CRITIQUE repointé colonnes 10-13, cellule 9 effacée (0x210F) ; ELMT tuile\n"
    "0x19D au lieu de 0x1B0 (vierge de remplissage des cartes réglages/custom) et 0x1B0\n"
    "remise à zéro. Preuves natives : captures frame25200 (menu/réglages) lues sur 88C94AEC.\n"
    "Contour menu : non reproduit (style natif EN identique). check_editor 87 PASS.\n"), encoding='utf-8')

# 6. Portée des rapports.
scope = {'version': 'alpha35', 'built_sha256': BUILT, 'patch_sha256': PATCH,
         'current_reports': {}, 'historical_or_prior_reports': {},
         'note': "Un rapport est courant si son empreinte SHA256 égale la ROM 88C94AEC… ou l'IPS 24BA1253… ; verification_editeur.json est générique et toujours courant.",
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
    if n.startswith('verification_') and n.endswith('.json') and n not in ('verification_portee_alpha35.json', 'verification_paquet_alpha35.json'):
        try: ident = sha_fields(json.loads((r / n).read_text(encoding='utf-8')))
        except Exception: continue
        cur = ({BUILT, PATCH} & set(ident.values())) or n == 'verification_editeur.json'
        scope['current_reports' if cur else 'historical_or_prior_reports'][n] = {
            'identification': ident,
            'scope': 'Current source checks' if cur else 'Earlier evidence only; not rerun on alpha35'}
(r / 'verification_portee_alpha35.json').write_text(json.dumps(scope, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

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
                str(folder / 'projet_fr.json'), 'work/package_alpha35_rebuilt.ips',
                '--rom-output', 'work/package_alpha35_rebuilt.sfc'], check=True, stdout=subprocess.DEVNULL)
assert Path('work/package_alpha35_rebuilt.ips').read_bytes() == (r / 'treasure_hunter_fr_alpha35.ips').read_bytes()
assert sha('work/package_alpha35_rebuilt.sfc') == BUILT

# 9. Rapport de paquet.
q = {'version': 'alpha35', 'payload_files': len(m),
     'checks': ['All extracted SHA256 hashes match', 'No ROM/save/emulator in archive',
                'Extracted toolkit reproduces published complete IPS and ROM byte-for-byte',
                'HUD/menu visual fixes verified natively on the rebuilt ROM (captures read by architect)'],
     'zip_sha256': sha(a), 'built_rom_sha256': BUILT, 'ips_sha256': PATCH,
     'limits': 'Credits not verified in game; dialogue tranche 3 pending; place banners consumer unobserved; not full translation certification'}
(r / 'verification_paquet_alpha35.json').write_text(json.dumps(q, indent=2) + '\n', encoding='utf-8')
print('PASS alpha35 package', len(m), 'payload files', a.stat().st_size, 'bytes')
print('ZIP SHA256', sha(a).upper())