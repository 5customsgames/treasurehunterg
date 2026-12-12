import json,hashlib,shutil,zipfile
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rom=Path('work/treasure_hunter_fr_alpha12.sfc');p=json.loads((r/'projet_fr.json').read_text(encoding='utf-8'));assert len(p['entries'])==2776 and len(p['assets'])==632 and sum(bool(x['french']) for x in p['entries']+p['assets'])==2434
assert sha(rom)==json.loads((r/'verification_construction.json').read_text())['built_sha256']
e=json.loads((r/'verification_editeur.json').read_text(encoding='utf-8'));assert all(sha(r/f)==h for f,h in e['files_sha256'].items())
tests=[]
for run,frames in [('alpha12_opening_final',[3100,3600,9000]),('alpha12_choice_a_final',[3100,3300]),('alpha12_choice_b_final',[3100,3300])]:
 f=Path('work/emulation')/run;m=json.loads((f/'run_manifest.json').read_text());assert m['exit_code']==0 and int(m['completed_frames'])==m['expected_frames']
 if 'opening' in run:assert m['rom_sha256']==sha(rom)
 tests.append(dict(run=run,manifest=m,frames_sha256={str(n):sha(f/f'frame{n:05d}.png') for n in frames}))
report=dict(version='alpha12',base_build_sha256=sha(rom),project_sha256=sha(r/'projet_fr.json'),tests=tests,observations=['French opening sampled at three frames','Native Oui/Non helpers A and B show both options fully','Down input moves cursor from Oui to Non in both helpers'],limitations='Initial-scene diagnostic question and calls to original choice helpers only; no answer confirmed and no natural scenario branches or minigames validated. New story scenes remain to review in context. Inventory/skills evidence applies to explicitly versioned earlier builds. Full script, graphics, full playthrough and final editorial review incomplete.')
(r/'verification_emulation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
f=r/'LIRE_MOI.txt';s=f.read_text(encoding='utf-8').replace('ALPHA 0.11','ALPHA 0.12',1).replace('État du 2 décembre 2026','État du 3 décembre 2026').replace('2 266 champs','2 434 champs').replace('1 652 répliques, dont 125 passages de tutoriel','1 818 répliques, dont 128 passages de tutoriel').replace('32 messages natifs','32 messages natifs').replace('30 messages natifs','32 messages natifs').replace('Tutoriels : 125 répliques','Tutoriels : 128 répliques').replace('Menus : 31 entrées natives séparées des dialogues, dont 30 brouillons.','Menus : 33 entrées natives séparées des dialogues, dont 32 brouillons.').replace('alpha11.ips','alpha12.ips');s+='''
ALPHA 0.12
166 nouvelles répliques et les deux copies natives du choix Oui/Non.
Les choix sont modifiables dans Menus, sous Choix Oui/Non (routine A/B).
Conserver le marqueur <F8:00> entre les deux options. Chaque option est
limitée à 48 pixels. L'ordre des réponses et le terminateur FE sont conservés.
L'ouverture et les deux fenêtres de choix ont été contrôlées sur le build
livré, avec déplacement du curseur de Oui vers Non. Les branches après
confirmation d'une réponse restent à vérifier dans les scènes réelles.
Les nouveaux dialogues couvrent l'incendie, Atlantis, les effets temporels
et le sauvetage de Mio. Le japonais corrige notamment les rôles des six
fées et des Gardiens, les fusions d'êtres vivants, l'orbe libérateur, ainsi
que les derniers échanges avec Papi. Un ancien contresens sur l'arme de
Falua est corrigé : elle lui est inutile, sans jugement de prestige.
''';s=s.replace('Les libellés Yes/No du choix restent en anglais et sont à traiter.','Les libellés Yes/No de cette ancienne version ont été traités en alpha 0.12.');f.write_text(s,encoding='utf-8')
f=r/'notes_techniques.txt';s=f.read_text(encoding='utf-8').replace('NOTES TECHNIQUES ALPHA 0.11','NOTES TECHNIQUES ALPHA 0.12');s+='''
ALPHA 0.12 — CHOIX NATIFS ET SCÉNARIO
M031 et M032 exposent les chaînes B6:F5DA et B6:F620, lues par les helpers
B6:F5C5 et B6:F5F7. Source Yes<F8:00>No FE ; JP はい<F8:00>いいえ FE.
Le français Oui<F8:00>Non prend un octet de plus. Il utilise donc une
relocalisation de flux avec retour au FE original, pas une écriture en place
qui déborderait sur le choix suivant, ni un terminateur FF de remplacement.
Le champ build_support est protégé comme les autres métadonnées source.
Les tests vérifient les 632 champs de tables, les séparateurs, les limites
par option et les événements qui suivent. Les diagnostics appellent les
helpers natifs après le premier dialogue, sans modifier la ROM distribuée.
Lectures de glyphes confirmées : 民 蛇 予 測 総 攻 撃 解 放 裂 洪 植,
puis 必 要 両 方. 不必要 dans BDA81 signifie inutile : ancienne lecture
erronée du mérite corrigée. Les fées scellent le Serpent-Monde avec l'aide
des Gardiens ; cinq fées et non cinq Gardiens sont ensuite emprisonnées.
L'orbe de libération est à chercher à l'Arbre-Monde. Les fusions concernent
les êtres vivants et non le déplacement des îles.
''';f.write_text(s,encoding='utf-8')
f=r/'etat_projet.json';d=json.loads(f.read_text(encoding='utf-8'));d.update(version='alpha 0.12',date_client='2026-12-03',built_rom_sha256=sha(rom),total_french_drafts=2434);d['dialogs'].update(french_drafts=1818,tutorials_classified=128)
for k,v in d.items():
 if isinstance(v,dict) and ('menu' in k):v.update(records=33,extracted_entries=33,french_drafts=32)
d['choice_messages']=dict(records=2,french_drafts=2,renderer_validation='Both native popup helpers viewed; cursor Oui to Non, answer confirmation and natural scenario branches unverified.');f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for run,n,out in [('alpha12_opening_final',3100,'apercu_intro_fr.png'),('alpha12_choice_a_final',3100,'apercu_choix_oui_fr.png'),('alpha12_choice_b_final',3300,'apercu_choix_non_fr.png')]:shutil.copyfile(Path('work/emulation')/run/f'frame{n:05d}.png',r/out)
files=['LIRE_MOI.txt','CREDITS.txt','Lancer_editeur.cmd','notes_techniques.txt','etat_projet.json','inventaire_roms.json','thg_tool.py','thg_codec.py','thg_project.py','thg_editor.py','projet_fr.json','jp_characters.json','dialog_source_roots.json','observed_short_roots.json','dialog_categories.json','treasure_hunter_fr_alpha12.ips','treasure_hunter_fr_alpha12.build.json','verification_construction.json','verification_editeur.json','verification_emulation.json','apercu_intro_fr.png','apercu_choix_oui_fr.png','apercu_choix_non_fr.png']
(r/'manifest_files.json').write_text(json.dumps({f:sha(r/f) for f in files},indent=2)+'\n',encoding='utf-8')
archive=r/'Atelier_Treasure_Hunter_FR_alpha12.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files+['manifest_files.json']:z.write(r/f,f)
with zipfile.ZipFile(archive) as z:z.extractall('work/package_check_alpha12')
print('Packaged',archive.stat().st_size)
