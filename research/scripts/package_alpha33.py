"""Empaqueteur alpha33 — livraison reproductible, à ne jamais relancer.

Construit Atelier_Treasure_Hunter_FR_alpha33.zip depuis les sources courantes :
build texte canonique du pipeline (projet_fr.json avec les 43 retouches
dialogues/assets alpha32+ et les 6 retouches tranche 2, SHA attendu dans
verification_construction.json), PLUS les deux patches cinéma hors pipeline
(intro FR v4, crédits FR v1) et un script de fusion portable. L'éditeur ne
compile que la portion texte ; la ROM alpha33 complète (texte + intro +
crédits) est produite par la fusion, SHA documenté dans le rapport.
Mise à jour des documents client (etat_projet, LIRE_MOI, notes_techniques),
rapport de portée, manifeste SHA256, ZIP, puis contrôle complet : extraction
dans un dossier propre, empreintes, reconstruction IPS/ROM à l'octet près
depuis le kit extrait.
Aucune ROM, sauvegarde, savestate, émulateur ni fichier temporaire dans le ZIP.
"""
from pathlib import Path
import hashlib, json, shutil, subprocess, sys, zipfile

BUILT = '592389623b6efbf46c5c067e0a8af14dedd535e5aa3690d86cd8922e77ea9de1'
FULL = '4da695268f0882b394d755edf091d0d09f3d3bbae752051b4a64507915b55851'
SRC = 'aa330a620d0091b82cccd22c2ac7580c8b78edae85a2f7076fafa918e697eb3b'
BASE = Path(r'C:\Users\UniKennY\Documents\Codex\2026-12-01\on-x20\work')
r = Path('outputs/treasure_hunter_fr')
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

# 0. Preuves d'entrée.
assert sha('work/roms/en.sfc') == SRC, 'base anglaise inattendue'
vc = json.loads((r / 'verification_construction.json').read_text(encoding='utf-8'))
assert vc['built_sha256'] == BUILT and vc['source_sha256'] == SRC, 'verification_construction incohérente'
assert sha('work/candidat_alpha33_text.ips') == vc['patch_sha256'], 'IPS texte != empreinte du rapport'
assert sha('work/candidat_alpha33_text.sfc') == BUILT, 'ROM texte != empreinte du rapport'
assert sha(BASE / 'build_intro' / 'thg_alpha33.sfc') == FULL, 'ROM fusionnée alpha33 != SHA documenté'
d = json.loads((r / 'projet_fr.json').read_text(encoding='utf-8'))
assert d['bottom_bar_pv'] is True and list(d.keys())[-1] == 'bottom_bar_pv', 'drapeau/projet incohérent'
a = r / 'Atelier_Treasure_Hunter_FR_alpha33.zip'
folder = Path('work/package_check_alpha33')
assert not a.exists() and not folder.exists(), 'Do not rerun release mutations'

# 1. Artefacts de build dans le dossier client.
shutil.copy2('work/candidat_alpha33_text.ips', r / 'treasure_hunter_fr_alpha33.ips')
shutil.copy2('work/candidat_alpha33_text.build.json', r / 'treasure_hunter_fr_alpha33.build.json')
shutil.copy2(BASE / 'build_intro' / 'intro_cine_fr_v4.ips', r / 'intro_cine_fr_v4.ips')
shutil.copy2('work/credits/credits_cine_fr_v1.ips', r / 'credits_cine_fr_v1.ips')

# 1bis. Script de fusion portable (texte + intro + crédits, contrôle chevauchement).
(r / 'merge_patch_alpha33.py').write_text('''"""Fusion alpha33 : en.sfc + IPS texte (éditeur) + intro v4 + crédits v1.
Usage : python merge_patch_alpha33.py <en.sfc> <texte.ips> <intro.ips> <credits.ips> <sortie.sfc>
Contrôle les chevauchements entre patches avant application. ROM en sortie hors ZIP.
"""
import sys, struct, hashlib

def parse_ips(path):
    data = open(path, 'rb').read()
    assert data[:5] == b'PATCH'
    recs = []; p = 5
    while data[p:p + 3] != b'EOF':
        o = int.from_bytes(data[p:p + 3], 'big'); n = int.from_bytes(data[p + 3:p + 5], 'big'); p += 5
        if n == 0:
            cnt = int.from_bytes(data[p:p + 2], 'big'); b = data[p + 2]; p += 3
            recs.append((o, cnt, bytes([b]) * cnt))
        else:
            recs.append((o, n, data[p:p + n])); p += n
    assert p + 3 == len(data)
    return recs

def ranges(recs):
    iv = sorted((o, o + n) for o, n, _ in recs); m = []
    for a, b in iv:
        if m and a <= m[-1][1]: m[-1][1] = max(m[-1][1], b)
        else: m.append([a, b])
    return [(a, b) for a, b in m]

def inter(ra, rb):
    out = []; i = j = 0
    while i < len(ra) and j < len(rb):
        a, b = ra[i]; c, dd = rb[j]
        lo, hi = max(a, c), min(b, dd)
        if lo < hi: out.append((lo, hi))
        if b < dd: i += 1
        else: j += 1
    return out

src, ips_t, ips_i, ips_c, out = sys.argv[1:6]
orig = open(src, 'rb').read()
rom = bytearray(orig); allr = []
for name, p in (('texte', ips_t), ('intro', ips_i), ('credits', ips_c)):
    rr = ranges(parse_ips(p))
    for pn, pr in allr:
        ov = inter(rr, pr)
        assert not ov, 'chevauchement %s x %s : %s' % (name, pn, ov)
    for o, n, dat in parse_ips(p):
        assert o + n <= len(rom)
        rom[o:o + n] = dat
    allr.append((name, rr))
    print('%s: %d enregistrements' % (name, len(parse_ips(p))))
open(out, 'wb').write(bytes(rom))
print('ROM: %s (%d o) SHA256 %s' % (out, len(rom), hashlib.sha256(bytes(rom)).hexdigest().upper()))
''', encoding='utf-8')

# 2. Liste : manifeste courant + nouveautés alpha33.
files = list(json.loads((r / 'manifest_files.json').read_text(encoding='utf-8')).keys())
for n in ['treasure_hunter_fr_alpha33.ips', 'treasure_hunter_fr_alpha33.build.json',
          'intro_cine_fr_v4.ips', 'credits_cine_fr_v1.ips', 'merge_patch_alpha33.py',
          'verification_portee_alpha33.json']:
    if n not in files: files.append(n)
assert len(files) == len(set(files)), 'manifeste en doublon'

# 3. État du projet.
p = r / 'etat_projet.json'; d = json.loads(p.read_text(encoding='utf-8'))
d.update(version='alpha 0.33', date_client='2026-12-18', built_rom_sha256=BUILT, total_french_drafts=3608)
d['alpha33'] = {
    'retouches': '11 dialogues (tranche 1) + 32 assets + 6 dialogues (tranche 2), relus face au japonais ; 15 champs inactifs confirmés vides',
    'editeur': 'nouvelles catégories « Crédits de fin » et « Intro », textes dans projet_fr.json (sections credits/intro), validation live ≤32/≤30 caractères',
    'cinema': 'intro FR v4 et crédits FR v1 fournis comme IPS séparés (hors pipeline éditeur) ; fusion via merge_patch_alpha33.py',
    'rom_complete': {'sha256': FULL, 'composition': 'texte alpha33 + intro_cine_fr_v4 + credits_cine_fr_v1, zéro chevauchement'},
    'verifie': 'intro FR capturée et lue dans Mesen sur la ROM complète (S1/S2/S4/S5, accents) ; éditeur 73 checks headless ; reconstruction octet près',
    'non_verifie': 'crédits de fin en jeu (fin de partie non atteinte) ; dialogue/menu en jeu sur alpha33 ; tranche 3 des dialogues (1780-2670) pas encore relue',
}
p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

# 4. LIRE_MOI.
p = r / 'LIRE_MOI.txt'; s = p.read_text(encoding='utf-8')
s = s.replace('ALPHA 0.32', 'ALPHA 0.33', 1)
s = s.replace('treasure_hunter_fr_alpha32.ips : patch de cette version de travail.',
              'treasure_hunter_fr_alpha33.ips : patch texte de cette version de travail.', 1)
s += ('\nALPHA 0.33 — RETOUCHES DE TRADUCTION ET CRÉDITS/INTRO ÉDITABLES\n'
      "43 retouches appliquées après relecture face au japonais (11 dialogues tranche 1,\n"
      "32 assets), puis 6 retouches supplémentaires (dialogues tranche 2, 890 entrées relues).\n"
      "L'éditeur gagne deux catégories : « Crédits de fin » et « Intro ». Leurs textes vivent\n"
      "dans projet_fr.json (sections credits et intro) et se valident en direct (longueur et\n"
      "caractères disponibles). L'IPS compilé depuis l'éditeur couvre la portion texte du jeu ;\n"
      "l'intro et les crédits de fin sont fournis en plus comme intro_cine_fr_v4.ips et\n"
      "credits_cine_fr_v1.ips, à fusionner dans cet ordre avec merge_patch_alpha33.py\n"
      "(python merge_patch_alpha33.py en.sfc texte.ips intro.ips credits.ips sortie.sfc).\n"
      "La ROM alpha33 complète (texte + intro + crédits) a été capturée dans Mesen : intro en\n"
      "français lisible et conforme (scènes 1, 2, 4, 5, accents vérifiés). Non testé : crédits\n"
      "de fin en jeu (il faut finir le jeu), dialogues/menu en jeu sur cette version, et la\n"
      "tranche 3 des dialogues (indices 1780-2670) reste à relire.\n")
p.write_text(s, encoding='utf-8')

# 5. Notes techniques.
p = r / 'notes_techniques.txt'
p.write_text(p.read_text(encoding='utf-8') + (
    '\nAlpha33 : retouches 11+32+6 dans projet_fr.json (statuses reviewed). Editeur : categories\n'
    "'credits' et 'intro' (thg_project.validate_screen_line, ≤32/≤30 caracteres, jeu fixe\n"
    "A-Z a-z espace . , ' a e e u) ; sections credits/intro de projet_fr.json avant bottom_bar_pv\n"
    "(formule A : CRLF, indent 2, sans newline final). Cinéma hors pipeline : intro_cine_fr_v4.ips\n"
    "(research/scripts/intro_fr_build_v2.py lit desormais projet_fr.json, octets identiques a la\n"
    "baseline) et credits_cine_fr_v1.ips (tilemap idx4 0x1619cd, 2330 o comp., tient dans le slot\n"
    "d'origine ; police accents 0x67-0x6B). Fusion : merge_patch_alpha33.py, controle de\n"
    "chevauchement, ROM complete 4da69526 (4 Mo). Preuve Mesen : intro lue aux frames 600/900/\n"
    "1500/1700/2100. Reconstruction canonique texte 59238962, IPS c8620e47.\n"), encoding='utf-8')

# 6. Portée des rapports.
scope = {'version': 'alpha33', 'built_sha256': BUILT, 'patch_sha256': vc['patch_sha256'],
         'full_rom_sha256': FULL, 'current_reports': {}, 'historical_or_prior_reports': {},
         'note': "Un rapport est courant si son empreinte SHA256 égale la reconstruction texte 59238962… ou l'IPS c8620e47… ; verification_editeur.json est générique et toujours courant.",
         'limits': ['Credits de fin non captures en jeu (fin de partie non atteinte)',
                    'Dialogues/menu en jeu non captures sur alpha33',
                    'Tranche 3 des dialogues (1780-2670) non relue',
                    'Annonces de bataille N000/N001 toujours non recâblées',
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
    if n.startswith('verification_') and n.endswith('.json') and n not in ('verification_portee_alpha33.json', 'verification_paquet_alpha33.json'):
        try: ident = sha_fields(json.loads((r / n).read_text(encoding='utf-8')))
        except Exception: continue
        cur = ({BUILT, vc['patch_sha256']} & set(ident.values())) or n == 'verification_editeur.json'
        scope['current_reports' if cur else 'historical_or_prior_reports'][n] = {
            'identification': ident,
            'scope': 'Current source checks' if cur else 'Earlier evidence only; not rerun on alpha33'}
(r / 'verification_portee_alpha33.json').write_text(json.dumps(scope, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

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
                str(folder / 'projet_fr.json'), 'work/package_alpha33_rebuilt.ips',
                '--rom-output', 'work/package_alpha33_rebuilt.sfc'], check=True, stdout=subprocess.DEVNULL)
assert Path('work/package_alpha33_rebuilt.ips').read_bytes() == (r / 'treasure_hunter_fr_alpha33.ips').read_bytes()
assert sha('work/package_alpha33_rebuilt.sfc') == BUILT

# 9. Rapport de paquet (après le ZIP : contient son empreinte).
q = {'version': 'alpha33', 'payload_files': len(m),
     'checks': ['All extracted SHA256 hashes match', 'No ROM/save/emulator in archive',
                'Extracted toolkit reproduces published IPS and canonical text ROM byte-for-byte',
                'Full merged ROM (text+intro+credits) intro verified natively in Mesen'],
     'zip_sha256': sha(a), 'built_text_rom_sha256': BUILT, 'full_rom_sha256': FULL,
     'limits': 'Reproducible incomplete alpha; credits not verified in game; dialogue tranche 3 pending; not full translation certification'}
(r / 'verification_paquet_alpha33.json').write_text(json.dumps(q, indent=2) + '\n', encoding='utf-8')
print('PASS alpha33 package', len(m), 'payload files', a.stat().st_size, 'bytes')
print('ZIP SHA256', sha(a).upper())