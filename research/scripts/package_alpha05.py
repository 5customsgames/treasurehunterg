import json,hashlib,shutil,zipfile
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
p=json.loads((r/'projet_fr.json').read_text(encoding='utf-8'));rom=Path('work/treasure_hunter_fr_alpha05.sfc')
counts={family:sum(bool(x['french']) for x in p['entries']+p['assets'] if x.get('family')==family) for family in ['events','inventory','battle_units','abilities','menu_messages']}
assert counts==dict(events=513,inventory=403,battle_units=101,abilities=80,menu_messages=29)
folder=Path('work/emulation/alpha05_opening_final');m=json.loads((folder/'run_manifest.json').read_text());assert m['exit_code']==0 and m['completed_frames']=='10000' and sha(rom)==m['rom_sha256']
e=json.loads((r/'verification_editeur.json').read_text(encoding='utf-8'));assert all(sha(r/f)==h for f,h in e['files_sha256'].items())
f=r/'LIRE_MOI.txt';s=f.read_text(encoding='utf-8').replace('ALPHA 0.4','ALPHA 0.5').replace('État du 1er décembre 2026','État du 2 décembre 2026').replace('889 champs','1 126 champs').replace('276 répliques, dont 39 passages de tutoriel','513 répliques, dont 60 passages de tutoriel').replace('Tutoriels : 39 répliques','Tutoriels : 60 répliques').replace('treasure_hunter_fr_alpha04.ips','treasure_hunter_fr_alpha05.ips')
s=s.replace('Les noms de combat sont limités à 10 octets par une routine native du jeu.','Le bouton Répartir les lignes recalcule les retours du dialogue selon la\nlargeur de la police, en gardant la ponctuation avec le mot précédent. Il\nconserve le texte si le résultat dépasse le nombre de lignes du cadre.\nCtrl+Z annule cette répartition en une seule opération. Les champs de menus\nrestent sur une seule ligne et ne proposent pas cette commande.\nLes noms de combat sont limités à 10 octets par une routine native du jeu.')
start=s.index('- Alpha 0.4 :');end=s.index('- La présentation de tous les objets',start)
s=s[:start]+'''- Alpha 0.5 : ouverture exécutée sur 10 000 images ; aide française affichée
  dans le vrai menu du groupe ; lecture de deux noms variables et d'une
  nouvelle réplique vérifiée dans des dialogues de diagnostic. Ces derniers
  ne valident pas encore la scène d'origine de ces répliques.
- Les anciens diagnostics sont ciblés sur leurs versions respectives ; ils
  ne certifient pas tous les écrans de la version courante.
'''+s[end:];f.write_text(s,encoding='utf-8')
f=r/'notes_techniques.txt';s=f.read_text(encoding='utf-8').replace('NOTES TECHNIQUES ALPHA 0.4','NOTES TECHNIQUES ALPHA 0.5');s+='''
ALPHA 0.5 — RÉPARTITION DES LIGNES ET NOUVEAUX DIALOGUES
237 répliques ajoutées : lot Sebia (101), lot Tania (136).
513 événements traduits au total, dont 60 classés comme tutoriels.
wrap_dialogue mesure les glyphes et variables, réserve 216 px en première
ligne puis 224 px, garde ! ? : ; avec le mot précédent et préserve l'ordre
des commandes. L'éditeur valide le résultat contre la capacité de la source
avant toute modification. Dépassement : texte initial conservé. Annulation
Tk groupée grâce à autoseparators=False pendant le remplacement.
Les marqueurs FC/BYTE non mesurés nécessitent une répartition manuelle.
Les tests de lecture de noms confirment les valeurs initiales Rain et Ponga
pour les variables 02 et 03. Brown est le père, pas le nom de ce singe.
Deux essais d'ouverture ont atteint la limite externe de 50 secondes sans
marqueur final ; ils ne sont pas utilisés comme preuve de réussite. Le
lanceur adapte désormais son délai au nombre d'images demandé. Un nouvel
essai complet de 10 000 images est exigé pour la version publiée.
''';f.write_text(s,encoding='utf-8')
d=json.loads((r/'etat_projet.json').read_text(encoding='utf-8'));d.update(version='alpha 0.5',date_client='2026-12-02',built_rom_sha256=sha(rom),total_french_drafts=1126);d['dialogs'].update(french_drafts=513,tutorials_classified=60);(r/'etat_projet.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
tests=[]
for run,frames,observation in [
 ('alpha05_opening_final',[3100,3600,9000,10000],'Opening reaches the declared 10000-frame end; sampled French opening dialogs fit.'),
 ('alpha05_real_menu',[22300],'Actual party menu displays Gérez votre groupe ici.; graphical menu labels/statistics remain English.'),
 ('alpha05_new_dialog',[3100],'Diagnostic displays the two lines of D0A84F9 without overflow; original scene remains unverified.'),
 ('alpha05_two_names',[3100],'Diagnostic displays Rain comprend Ponga !? with both native player-name expansions.')]:
 folder=Path('work/emulation')/run;m=json.loads((folder/'run_manifest.json').read_text());assert m['exit_code']==0 and int(m['completed_frames'])==m['expected_frames']
 tests.append(dict(run=run,manifest=m,frames_sha256={str(n):sha(folder/f'frame{n:05d}.png') for n in frames},visual_observation=observation))
failed=[dict(run=n,manifest=json.loads((Path('work/emulation')/n/'run_manifest.json').read_text()),result='No completion marker before the 50-second test-runner deadline; not accepted as a passing test.') for n in ['alpha05_opening','alpha05_opening_serial']]
report=dict(version='alpha05',base_build_sha256=sha(rom),project_sha256=sha(r/'projet_fr.json'),tests=tests,unsuccessful_attempts=failed,limitations='Targeted opening, party-menu help and diagnostic dialog readers only. New dialogs require original-scene review. Populated inventory/ability menus, combat layouts and full playthrough remain unverified.')
(r/'verification_emulation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for run,n,out in [('alpha05_opening_final',3100,'apercu_intro_fr.png'),('alpha05_real_menu',22300,'apercu_menu_fr.png'),('alpha05_two_names',3100,'apercu_lecture_noms_fr.png')]:shutil.copyfile(Path('work/emulation')/run/f'frame{n:05d}.png',r/out)
files=['LIRE_MOI.txt','CREDITS.txt','Lancer_editeur.cmd','notes_techniques.txt','etat_projet.json','inventaire_roms.json','thg_tool.py','thg_codec.py','thg_project.py','thg_editor.py','projet_fr.json','jp_characters.json','dialog_source_roots.json','observed_short_roots.json','dialog_categories.json','treasure_hunter_fr_alpha05.ips','treasure_hunter_fr_alpha05.build.json','verification_construction.json','verification_editeur.json','verification_emulation.json','apercu_intro_fr.png','apercu_menu_fr.png','apercu_lecture_noms_fr.png']
manifest={f:sha(r/f) for f in files};(r/'manifest_files.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
archive=r/'Atelier_Treasure_Hunter_FR_alpha05.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files+['manifest_files.json']:z.write(r/f,f)
with zipfile.ZipFile(archive) as z:z.extractall('work/package_check_alpha05')
print(archive,archive.stat().st_size,'octets')
