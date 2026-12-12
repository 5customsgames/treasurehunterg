import json,hashlib,shutil,zipfile
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');p=json.loads((r/'projet_fr.json').read_text(encoding='utf-8'))
f=r/'LIRE_MOI.txt';s=f.read_text(encoding='utf-8').replace('ALPHA 0.2','ALPHA 0.3').replace('456 champs','649 champs').replace("39 répliques de l'introduction et du souvenir du père",'151 répliques, dont 24 passages de tutoriel').replace('14 noms','15 noms').replace('  - 15 noms d’unités de combat.','  - 15 noms d’unités de combat.').replace("  - 14 noms d'unités de combat.","  - 15 noms d'unités de combat.")
s=s.replace("  - 15 noms d'unités de combat.","  - 15 noms d'unités de combat ;\n  - 80 champs de techniques, pièges et sorts (40 emplacements, 34 paires distinctes).")
s=s.replace('- Compétences, lieux, menus et tutoriels : catégories distinctes prévues,\n  leur extraction dédiée reste à terminer.','- Compétences : 40 emplacements séparant nom et description ; techniques,\n  pièges et sorts identifiés. Six emplacements dupliquent une autre paire.\n- Tutoriels : 24 répliques explicitement classées, couverture partielle.\n- Lieux et menus : catégories distinctes, extraction dédiée à poursuivre.')
s=s.replace('519 champs','599 champs').replace('treasure_hunter_fr_alpha02.ips','treasure_hunter_fr_alpha03.ips')
s=s.replace('- Diagnostics Mesen : lecture native des noms d’objet et de combat, description', '- Diagnostics Mesen : lecture native des noms d’objet et de combat, description')
s=s.replace('- La présentation de tous les objets', '- Alpha 0.3 : ouverture exécutée sur 16 000 images ; nom de technique lu par\n  le lecteur natif. Ces essais ne valident pas encore les menus de compétences.\n- La présentation de tous les objets')
f.write_text(s,encoding='utf-8')
f=r/'notes_techniques.txt';s=f.read_text(encoding='utf-8').replace('519 champs','599 champs');s+='''
ALPHA 0.3 — TABLE DES COMPÉTENCES ET BORNES DE TEXTE
40 paires nom/description à 0172EA, pointeurs 16 bits en banque CPU 9C.
IDs de jeu 8B..B2, 34 paires distinctes et 6 copies conservées explicitement.
Ces champs utilisent les mêmes relais de dictionnaire natif que les objets.
Les sources des compétences, terminateur compris, sont réservées : le FF final
à 0E7D44 ne peut pas servir de trou libre pour un autre texte.
Les chaînes inline de 3 à 5 octets emploient un relais court ; une redirection
absolue de 5 octets nécessite au moins 6 octets avec le terminateur original.
Le reste du contenu remplacé est rembourré d'espaces sans opérandes tronqués.
Un second contrôle simule le pré-parcours des événements CF03/FDA0 et vérifie
que chaque chaîne traduite garde sa frontière originale.
''';f.write_text(s,encoding='utf-8')
f=r/'etat_projet.json';d=json.loads(f.read_text(encoding='utf-8'));d.update(version='alpha 0.3',built_rom_sha256=hashlib.sha256(Path('work/treasure_hunter_fr_alpha03.sfc').read_bytes()).hexdigest());d['battle_names']['french_drafts']=15;d['dialogs']['french_drafts']=151;d['dialogs']['tutorials_classified']=24;d['abilities']=dict(slots=40,distinct_pairs=34,fields=80,french_drafts=80,final_in_game_review=False);d['unextracted_categories']=['places','menus'];d['total_french_drafts']=649;f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
old=json.loads((r/'verification_emulation.json').read_text(encoding='utf-8'))
tests=[]
for name,frames,observation in [('alpha03_final_opening',[3100,3600,9000,15000,16000],'Opening advances normally; selected French dialog frames fit their original boxes.'),('alpha03_ability',[3100],'Native F8 16 reader displays Heurt and the French description in a diagnostic dialog.')]:
 folder=Path('work/emulation')/name
 tests.append(dict(run=name,manifest=json.loads((folder/'run_manifest.json').read_text()),frames_sha256={str(n):sha(folder/f'frame{n:05d}.png') for n in frames},visual_observation=observation))
report=dict(base_build_sha256=sha(Path('work/treasure_hunter_fr_alpha03.sfc')),project_sha256=sha(r/'projet_fr.json'),tests=tests,earlier_alpha02_tests=old['tests'],limitations='Targeted opening and text-reader checks only. Ability/inventory screens, all dialogs, combat and full playthrough remain unverified. Earlier tests apply to the frozen alpha02 build.')
(r/'verification_emulation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
shutil.copyfile('work/emulation/alpha03_final_opening/frame03100.png',r/'apercu_intro_fr.png');shutil.copyfile('work/emulation/alpha03_ability/frame03100.png',r/'apercu_technique_fr.png')
files=['LIRE_MOI.txt','CREDITS.txt','Lancer_editeur.cmd','notes_techniques.txt','etat_projet.json','inventaire_roms.json','thg_tool.py','thg_codec.py','thg_project.py','thg_editor.py','projet_fr.json','jp_characters.json','dialog_source_roots.json','observed_short_roots.json','dialog_categories.json','treasure_hunter_fr_alpha03.ips','treasure_hunter_fr_alpha03.build.json','verification_construction.json','verification_editeur.json','verification_emulation.json','apercu_intro_fr.png','apercu_technique_fr.png']
manifest={f:sha(r/f) for f in files};(r/'manifest_files.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
archive=r/'Atelier_Treasure_Hunter_FR_alpha03.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files+['manifest_files.json']:z.write(r/f,f)
print(archive,archive.stat().st_size)
with zipfile.ZipFile(archive) as z:z.extractall('work/package_check_alpha03')
