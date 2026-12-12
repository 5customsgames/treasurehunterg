import json,hashlib,shutil,zipfile
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
p=json.loads((r/'projet_fr.json').read_text(encoding='utf-8'));rom=Path('work/treasure_hunter_fr_alpha07.sfc')
counts={family:sum(bool(x['french']) for x in p['entries']+p['assets'] if x.get('family')==family) for family in ['events','inventory','battle_units','abilities','menu_messages']}
assert counts==dict(events=694,inventory=403,battle_units=101,abilities=80,menu_messages=30)
assert sha(rom)==json.loads((r/'verification_construction.json').read_text())['built_sha256']
e=json.loads((r/'verification_editeur.json').read_text(encoding='utf-8'));assert all(sha(r/f)==h for f,h in e['files_sha256'].items())
f=r/'LIRE_MOI.txt';s=f.read_text(encoding='utf-8').replace('ALPHA 0.6','ALPHA 0.7').replace('1 236 champs','1 308 champs').replace('622 répliques, dont 65 passages de tutoriel','694 répliques, dont 79 passages de tutoriel').replace('Tutoriels : 65 répliques','Tutoriels : 79 répliques').replace('treasure_hunter_fr_alpha06.ips','treasure_hunter_fr_alpha07.ips')
start=s.index('- Alpha 0.6 :');end=s.index('- Les anciens diagnostics',start)
s=s[:start]+'''- Alpha 0.7 : ouverture exécutée sur 10 000 images. Les 34 paires distinctes
  de noms et descriptions de compétences ont été relues dans le menu natif :
  cinq techniques, cinq pièges et vingt-quatre sorts, avec défilement.
  Ces listes sont chargées en mémoire pour le test. Les sorts sont affichés
  sur Red pour vérifier le texte ; cela ne valide ni leur propriétaire réel,
  ni leur apprentissage, ni leurs effets ou coûts pendant les combats.
- Les essais d'inventaire de l'alpha 0.6 avaient vérifié huit objets, ainsi
  que l'équipement et le don. Ils restent limités à cette version de test.
'''+s[end:];f.write_text(s,encoding='utf-8')
f=r/'notes_techniques.txt';s=f.read_text(encoding='utf-8').replace('NOTES TECHNIQUES ALPHA 0.6','NOTES TECHNIQUES ALPHA 0.7');s+='''
ALPHA 0.7 — LIVRES, FORÊT ET LISTES DE COMPÉTENCES
72 répliques ajoutées : livres, habitants transformés, grenouille et arrivée
des adversaires. Source japonaise lue avec 32 glyphes supplémentaires.
Gamrius VI (6世), pas sixième siècle ; urne d'exil téléportante, pas funéraire ;
plus les PV sont faibles, plus le croc est puissant ; violon = illusion sur
une cible à une case, et non confusion de zone. Hilhaide (ヒルハイデ) reste
une transcription provisoire à harmoniser (anglais Hilbade).

Le menu vérifie le compteur de compétences à PC 0107AA. La lecture de la
liste à PC 015A8D utilise 1D2A+Y. Table des décalages d'acteur à PC 0159EA :
00 10 20 30. Compteurs WRAM 7E1D26..29 ; liste 7E1D2A + acteur*16.
Fixtures Red : cinq techniques 8B..8F. Blue : cinq pièges 93..97.
Trois autres fixtures portent huit sorts chacune (9B..A2, A3..AA, AB..B2)
sur Red, uniquement pour le contrôle du lecteur, du défilement et du texte.
Elles ne représentent pas une acquisition valide de ces sorts par Red.
Les traces confirment les compteurs et identifiants stables, les captures
couvrent chaque paire distincte et les colonnes de coûts. La description
d'Élan a été reformulée en 215 pixels : PA max. de la cible : légère hausse.
Aucun paramètre de coût ou effet de combat n'a été changé dans le patch.
L'apprentissage naturel et les combats réels restent à vérifier.
''';f.write_text(s,encoding='utf-8')
d=json.loads((r/'etat_projet.json').read_text(encoding='utf-8'));d.update(version='alpha 0.7',built_rom_sha256=sha(rom),total_french_drafts=1308);d['dialogs'].update(french_drafts=694,tutorials_classified=79);d['abilities']['renderer_validation']='All 34 distinct name/description pairs viewed in native scrolling menus using WRAM fixtures; no natural learning or combat validation.';d['inventory']['renderer_validation']='Targeted alpha06 evidence only: eight WRAM-seeded items displayed; native equip/give checked, not exhaustive.';(r/'etat_projet.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
tests=[]
folder=Path('work/emulation/alpha07_opening_final');m=json.loads((folder/'run_manifest.json').read_text());assert m['rom_sha256']==sha(rom) and m['exit_code']==0 and m['completed_frames']=='10000'
tests.append(dict(run='alpha07_opening_final',manifest=m,frames_sha256={str(n):sha(folder/f'frame{n:05d}.png') for n in [3100,3600,9000,10000]},visual_observation='Opening reaches declared end; sampled French opening dialogs fit.'))
report=dict(version='alpha07',base_build_sha256=sha(rom),project_sha256=sha(r/'projet_fr.json'),tests=tests,skill_evidence='verification_competences.json',limitations='Targeted opening and skill-list fixtures only. Natural skill learning, character ownership, casting/target areas, all other equipment/menu/graphics, new dialog original scenes and full playthrough remain unverified.')
(r/'verification_emulation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for run,n,out in [('alpha07_opening_final',3100,'apercu_intro_fr.png'),('alpha07_red_final',22700,'apercu_techniques_fr.png'),('alpha07_blue_final',22500,'apercu_pieges_fr.png'),('alpha07_magic2_final',22300,'apercu_sorts_fr.png')]:shutil.copyfile(Path('work/emulation')/run/f'frame{n:05d}.png',r/out)
files=['LIRE_MOI.txt','CREDITS.txt','Lancer_editeur.cmd','notes_techniques.txt','etat_projet.json','inventaire_roms.json','thg_tool.py','thg_codec.py','thg_project.py','thg_editor.py','projet_fr.json','jp_characters.json','dialog_source_roots.json','observed_short_roots.json','dialog_categories.json','treasure_hunter_fr_alpha07.ips','treasure_hunter_fr_alpha07.build.json','verification_construction.json','verification_editeur.json','verification_emulation.json','verification_competences.json','apercu_intro_fr.png','apercu_techniques_fr.png','apercu_pieges_fr.png','apercu_sorts_fr.png']
manifest={f:sha(r/f) for f in files};(r/'manifest_files.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
archive=r/'Atelier_Treasure_Hunter_FR_alpha07.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files+['manifest_files.json']:z.write(r/f,f)
with zipfile.ZipFile(archive) as z:z.extractall('work/package_check_alpha07')
print(archive,archive.stat().st_size,'octets')
