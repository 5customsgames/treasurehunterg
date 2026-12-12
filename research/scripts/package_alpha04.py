import json,hashlib,shutil,zipfile
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
p=json.loads((r/'projet_fr.json').read_text(encoding='utf-8'));rom=Path('work/treasure_hunter_fr_alpha04.sfc')
counts={family:sum(bool(x['french']) for x in p['entries']+p['assets'] if x.get('family')==family) for family in ['events','inventory','battle_units','abilities','menu_messages']}
assert counts==dict(events=276,inventory=403,battle_units=101,abilities=80,menu_messages=29)
assert sha(rom)==json.loads(Path('work/emulation/alpha04_final_opening/run_manifest.json').read_text())['rom_sha256']
f=r/'LIRE_MOI.txt';s=f.read_text(encoding='utf-8').replace('ALPHA 0.3','ALPHA 0.4').replace('649 champs','889 champs').replace('151 répliques, dont 24 passages de tutoriel','276 répliques, dont 39 passages de tutoriel').replace("15 noms d'unités de combat ;","101 noms d'unités de combat ;").replace('40 emplacements, 34 paires distinctes).','40 emplacements, 34 paires distinctes) ;\n  - 29 messages natifs d’aide et d’erreur dans la rubrique Menus.')
s=s.replace('Les 11 pointeurs de remplissage',"Une entrée de combat dynamique (B069) reste à identifier ; les trois\nemplacements réservés sont conservés. Le message de menu zéro, monocaractère,\nreste également intact pour analyse.\nLes 11 pointeurs de remplissage")
s=s.replace('Tutoriels : 24 répliques','Tutoriels : 39 répliques').replace('- Lieux et menus : catégories distinctes, extraction dédiée à poursuivre.','- Menus : 30 entrées natives séparées des dialogues, dont 29 brouillons.\n  Les libellés graphiques de menus restent à traiter.\n- Lieux : catégorie distincte, extraction dédiée à poursuivre.').replace('599 champs','629 champs').replace('treasure_hunter_fr_alpha03.ips','treasure_hunter_fr_alpha04.ips')
s=s.replace('- Alpha 0.3 : ouverture exécutée sur 16 000 images ; nom de technique lu par\n  le lecteur natif. Ces essais ne valident pas encore les menus de compétences.','- Alpha 0.4 : ouverture exécutée sur 16 000 images ; aide française affichée\n  dans le vrai menu du groupe ; nom de combat de dix lettres et message avec\n  nom du héros vérifiés par le lecteur natif. Les menus de compétences et\n  l’inventaire rempli restent à tester. Les anciens diagnostics sont ciblés\n  sur leurs versions respectives ; ils ne certifient pas tous les écrans.')
s=s.replace('Les filtres séparent catégories, types de champs et rôles de combat.','Les filtres séparent catégories, types de champs et rôles de combat.\nMenus possède un filtre Messages. Les noms complets du bestiaire restent\nconsultables même lorsque leur version de combat doit être abrégée.')
f.write_text(s,encoding='utf-8')
f=r/'notes_techniques.txt';s=f.read_text(encoding='utf-8').replace('NOTES TECHNIQUES ALPHA 0.2','NOTES TECHNIQUES ALPHA 0.4').replace('599 champs','629 champs');s+='''
ALPHA 0.4 — MESSAGES DU MOTEUR
29 pointeurs 16 bits à 011F5D. La routine CPU 82:9F3A lit cette table,
fixe la banque CPU 83 et place l'adresse dans 18C1..18C3. L'identifiant natif
est l'offset de deux octets dans la table (2 * index de fiche).
Le message zéro est monocaractère et reste intact pour analyse.
L'aide du groupe à 01D48A est référencée hors table et observée par le lecteur
VWF dans le véritable menu. Elle n'a pas de pointeur relocalisable recensé.
Ces 30 entrées sont dans la famille menu_messages, rubrique menus ; elles
emploient des relais natifs et restent séparées des événements 0F.
Les libellés graphiques des menus et d'autres familles restent à extraire.
F8 0C/0E/14 réserve 48 px de nom de personnage ; F8 10/12, 80 px de nom
de combat ; F8 16, 100 px d'objet ou de compétence. Les variables ne sont
plus ignorées dans l'estimation des largeurs. Ce sont des budgets conservateurs.
Le bestiaire comprend 101 brouillons ; B069 contient un nom dynamique en JP
(10 F8 0C 00 FF), contre J-Elf en anglais : identification encore requise.
Les libellés de combat restent limités à 10 octets ; les noms complets sont
conservés dans canonical_french, indépendamment de la ROM.
''';f.write_text(s,encoding='utf-8')
d=json.loads((r/'etat_projet.json').read_text(encoding='utf-8'));d.update(version='alpha 0.4',built_rom_sha256=sha(rom),total_french_drafts=889);d['dialogs'].update(french_drafts=276,tutorials_classified=39);d['battle_names'].update(french_drafts=101,unresolved_dynamic_entry='B069.name');d['menus']=dict(extracted_entries=30,french_drafts=29,held_for_analysis=['M000.message'],graphic_labels_translated=False);d['unextracted_categories']=['places'];(r/'etat_projet.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
tests=[]
for run,frames,observation in [
 ('alpha04_final_opening',[3100,3600,9000,16000],'Opening advances normally; sampled French dialogs fit their original boxes.'),
 ('alpha04_real_menu',[22300],'Actual party menu displays Gérez votre groupe ici. Graphical English labels and statistics remain untranslated.'),
 ('alpha04_menu_dynamic',[3100],'Native dictionary message displays Red : PA déjà au maximum. with dynamic player name and correct accent.'),
 ('alpha04_battle_ten',[3100],'Native battle-name reader displays all ten letters of Signifiant without truncation.')]:
 folder=Path('work/emulation')/run;m=json.loads((folder/'run_manifest.json').read_text());assert m['exit_code']==0 and int(m['completed_frames'])==m['expected_frames']
 tests.append(dict(run=run,manifest=m,frames_sha256={str(n):sha(folder/f'frame{n:05d}.png') for n in frames},visual_observation=observation))
report=dict(version='alpha04',base_build_sha256=sha(rom),project_sha256=sha(r/'projet_fr.json'),tests=tests,limitations='Targeted opening, party-menu help and native text-reader checks only. All other dialogs, populated inventory/ability menus, combat layouts and full playthrough remain unverified.')
(r/'verification_emulation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for run,n,out in [('alpha04_final_opening',3100,'apercu_intro_fr.png'),('alpha04_real_menu',22300,'apercu_menu_fr.png'),('alpha04_battle_ten',3100,'apercu_bestiaire_fr.png')]:shutil.copyfile(Path('work/emulation')/run/f'frame{n:05d}.png',r/out)
files=['LIRE_MOI.txt','CREDITS.txt','Lancer_editeur.cmd','notes_techniques.txt','etat_projet.json','inventaire_roms.json','thg_tool.py','thg_codec.py','thg_project.py','thg_editor.py','projet_fr.json','jp_characters.json','dialog_source_roots.json','observed_short_roots.json','dialog_categories.json','treasure_hunter_fr_alpha04.ips','treasure_hunter_fr_alpha04.build.json','verification_construction.json','verification_editeur.json','verification_emulation.json','apercu_intro_fr.png','apercu_menu_fr.png','apercu_bestiaire_fr.png']
manifest={f:sha(r/f) for f in files};(r/'manifest_files.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
archive=r/'Atelier_Treasure_Hunter_FR_alpha04.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files+['manifest_files.json']:z.write(r/f,f)
with zipfile.ZipFile(archive) as z:z.extractall('work/package_check_alpha04')
print(archive,archive.stat().st_size,'octets')
