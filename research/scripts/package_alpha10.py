import json,hashlib,shutil,zipfile
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rom=Path('work/treasure_hunter_fr_alpha10.sfc');p=json.loads((r/'projet_fr.json').read_text(encoding='utf-8'));assert sum(bool(x['french']) for x in p['entries']+p['assets'])==2008
assert sha(rom)==json.loads((r/'verification_construction.json').read_text())['built_sha256']
e=json.loads((r/'verification_editeur.json').read_text(encoding='utf-8'));assert all(sha(r/f)==h for f,h in e['files_sha256'].items())
tests=[]
for run,frames in [('alpha10_opening_final',[3100,3600,9000]),('alpha10_short_final',[3100]),('alpha10_queen_final',[3100])]:
 f=Path('work/emulation')/run;m=json.loads((f/'run_manifest.json').read_text());assert m['exit_code']==0 and int(m['completed_frames'])==m['expected_frames']
 if 'opening' in run:assert m['rom_sha256']==sha(rom)
 tests.append(dict(run=run,manifest=m,frames_sha256={str(n):sha(f/f'frame{n:05d}.png') for n in frames}))
report=dict(version='alpha10',base_build_sha256=sha(rom),project_sha256=sha(r/'projet_fr.json'),tests=tests,limitations='Opening and two diagnostic dialogue readers only. One diagnostic enters a real relocated 3-byte source slot; neither proves original scene behavior. Inventory/skills reports apply only to their explicitly versioned earlier builds. Full translation, graphics, all gameplay paths and editorial review incomplete.')
(r/'verification_emulation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
f=r/'LIRE_MOI.txt';s=f.read_text(encoding='utf-8').replace('ALPHA 0.9','ALPHA 0.10',1).replace('1 637 champs','2 008 champs').replace('1 023 répliques','1 394 répliques').replace('alpha09.ips','alpha10.ips');s+='''
ALPHA 0.10
371 nouvelles répliques : Baleine, Falua, Koropokkuru, pyramide, château
et reine. Les traductions ont été confrontées au japonais. Les suites
séparées en plusieurs entrées portent des notes de correspondance.
Corrections : pleurs de Baleine, voix abîmée de Falua, légende au passé,
énigmes directionnelles, identité de Rarakyû, explication de Stonehenge.
Shirururin reprend le nom japonais de la reine (Charlene en anglais).
Les étages suivent l'usage français : 1階 = rez-de-chaussée.
L'ouverture et deux dialogues de diagnostic ont été contrôlés sur cette
version. Un diagnostic passe par une véritable entrée source de trois
octets relocalisée ; cela ne valide pas ses conditions dans la scène d'origine.
Les essais d'inventaire alpha 0.9 et de compétences alpha 0.7 restent des
preuves limitées à ces versions, sans couverture complète du jeu.
''';f.write_text(s,encoding='utf-8')
f=r/'notes_techniques.txt';s=f.read_text(encoding='utf-8').replace('NOTES TECHNIQUES ALPHA 0.9','NOTES TECHNIQUES ALPHA 0.10');s+='''
ALPHA 0.10 — 371 DIALOGUES
Entrées successives traduites ensemble ; suites signalées dans les notes.
Le slot E88B1 (3 octets) utilise le relais natif déjà pris en charge par
le générateur, sans déplacement de FF ni de l'événement suivant.
Glyphes lus : 足178 肩346 陣366 恵39E 岩20A. L'énigme de Goganba
concerne pieds, yeux, mains et épaules. E9F12 évoque rochers et cercle.
Stonehenge : おきゅう signifie moxibustion et ツボ points vitaux, pas urnes.
Le texte de deuil EF4DD contient une portion JP mal décodée, notée dans
le projet. EF622 dit prince en JP, roi en anglais ; rôle omis en français
jusqu'à vérification visuelle de la scène, devoirs conservés.
Rarakyû est harmonisée avec B095 ; Emon anglais est エモノ, une proie.
Les ajouts anglais sur dix mille ans et conquête de la Terre sont absents JP.
''';f.write_text(s,encoding='utf-8')
f=r/'etat_projet.json';d=json.loads(f.read_text(encoding='utf-8'));d.update(version='alpha 0.10',built_rom_sha256=sha(rom),total_french_drafts=2008);d['dialogs']['french_drafts']=1394;f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for run,n,out in [('alpha10_opening_final',3100,'apercu_intro_fr.png'),('alpha10_short_final',3100,'apercu_suite_courte_fr.png'),('alpha10_queen_final',3100,'apercu_reine_fr.png')]:shutil.copyfile(Path('work/emulation')/run/f'frame{n:05d}.png',r/out)
old=json.loads((r/'manifest_files.json').read_text());files=[f.replace('alpha09','alpha10') for f in old if f not in ['verification_inventaire.json','apercu_fruit_dialogue_fr.png','apercu_inventaire_fr.png']]+['apercu_suite_courte_fr.png','apercu_reine_fr.png']
(r/'manifest_files.json').write_text(json.dumps({f:sha(r/f) for f in files},indent=2)+'\n',encoding='utf-8')
archive=r/'Atelier_Treasure_Hunter_FR_alpha10.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files+['manifest_files.json']:z.write(r/f,f)
with zipfile.ZipFile(archive) as z:z.extractall('work/package_check_alpha10')
print('Packaged',archive.stat().st_size)
