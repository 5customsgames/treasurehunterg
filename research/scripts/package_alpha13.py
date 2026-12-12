import json,hashlib,shutil,zipfile
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rom=Path('work/treasure_hunter_fr_alpha13.sfc');p=json.loads((r/'projet_fr.json').read_text(encoding='utf-8'));assert len(p['entries'])==2776 and len(p['assets'])==632 and sum(bool(x['french']) for x in p['entries']+p['assets'])==2614
assert sha(rom)==json.loads((r/'verification_construction.json').read_text())['built_sha256']
e=json.loads((r/'verification_editeur.json').read_text(encoding='utf-8'));assert all(sha(r/f)==h for f,h in e['files_sha256'].items())
tests=[]
for run,frames in [('alpha13_opening_final',[3100,3600,9000]),('alpha13_alias_default_final',[3100]),('alpha13_alias_renamed_final',[3100])]:
 f=Path('work/emulation')/run;m=json.loads((f/'run_manifest.json').read_text());assert m['exit_code']==0 and int(m['completed_frames'])==m['expected_frames']
 if 'opening' in run:assert m['rom_sha256']==sha(rom)
 tests.append(dict(run=run,manifest=m,frames_sha256={str(n):sha(f/f'frame{n:05d}.png') for n in frames}))
report=dict(version='alpha13',base_build_sha256=sha(rom),project_sha256=sha(r/'projet_fr.json'),tests=tests,observations=['French opening sampled at three frames','Restored FF708 displays J. Red with default name','Same diagnostic displays J. ALICE after five-letter WRAM name fixture'],renamed_fixture=dict(address='7E:1B5F',frame=2900,name='ALICE'),limitations='Initial-scene name-reader diagnostic only. Original three scenes and character-name entry not validated. New story scenes remain to review in context. Inventory/skills/choice-popup evidence applies to explicitly versioned earlier builds. Battle alias B069, full script, graphics, full playthrough and final editorial review incomplete.')
(r/'verification_emulation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
f=r/'LIRE_MOI.txt';s=f.read_text(encoding='utf-8').replace('ALPHA 0.12','ALPHA 0.13',1).replace('2 434 champs','2 614 champs').replace('1 818 répliques','1 998 répliques').replace('alpha12.ips','alpha13.ips');s+='''
ALPHA 0.13
180 répliques supplémentaires : adieux, Arbre-Monde, gravité, retrouvailles
avec Brown et monde du dessous. Les cadres et commandes restent contrôlés.
Trois noms dynamiques J. suivi du nom du héros ont été rétablis depuis le
japonais, là où l'anglais les avait remplacés par J-Elf. Une exception
limitée aux trois signatures source autorise exactement F8:0C00 ; les
contrôles restent stricts pour les autres textes. Le nom de combat B069
reste à analyser séparément.
Sur le build livré, l'ouverture et un lecteur de nom ont été vérifiés.
Le diagnostic affiche J. Red, puis J. ALICE avec un nom de test modifié en
mémoire. Cela ne valide pas les trois scènes d'origine ni le changement
de nom au démarrage. Les 24 contrôles de construction et les 24 vérifications
de l'éditeur passent. Le jeu reste partiellement traduit et en brouillon.
''';f.write_text(s,encoding='utf-8')
f=r/'notes_techniques.txt';s=f.read_text(encoding='utf-8').replace('NOTES TECHNIQUES ALPHA 0.12','NOTES TECHNIQUES ALPHA 0.13');s+='''
ALPHA 0.13 — NOMS RÉTABLIS
RESTORED_PLAYER_NAMES référence FF708, FF8B5, FF906 et leurs octets anglais.
Seul F8:0C00 est restauré pour ces textes, sur la foi du japonais où figure
J. suivi du héros. Le contrôle de signature couvre adresse, raw_hex et ROM.
Un autre acteur, un double nom ou une insertion non répertoriée est refusé.
84:E611 lit les pointeurs 82:A189, dont 1B5F pour le premier héros ; copie
limitée à cinq glyphes vers 7E:F700, suivie d'un retour au flux.
Les diagnostics de nom modifient seulement une copie de ROM et un nom
WRAM. Aucun patch de logique de jeu n'est livré. La copie de nom de combat
sur dix octets requiert une analyse distincte : B069 reste intact.
Glyphes lus : 旧 運 活 J 丘 側. Un ancien monde à transformer ne signifie
pas retrouver une gloire passée. Les sept outils furent créés pour gagner
l'Arbre-Monde. Leur aventure a perturbé l'attraction du monde du dessous.
''';f.write_text(s,encoding='utf-8')
f=r/'etat_projet.json';d=json.loads(f.read_text(encoding='utf-8'));d.update(version='alpha 0.13',built_rom_sha256=sha(rom),total_french_drafts=2614);d['dialogs'].update(french_drafts=1998,restored_dynamic_names=3);f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for run,n,out in [('alpha13_opening_final',3100,'apercu_intro_fr.png'),('alpha13_alias_default_final',3100,'apercu_nom_red_fr.png'),('alpha13_alias_renamed_final',3100,'apercu_nom_modifie_fr.png')]:shutil.copyfile(Path('work/emulation')/run/f'frame{n:05d}.png',r/out)
old=json.loads((r/'manifest_files.json').read_text());files=[f.replace('alpha12','alpha13') for f in old if f not in ['apercu_choix_oui_fr.png','apercu_choix_non_fr.png']]+['apercu_nom_red_fr.png','apercu_nom_modifie_fr.png']
(r/'manifest_files.json').write_text(json.dumps({f:sha(r/f) for f in files},indent=2)+'\n',encoding='utf-8');archive=r/'Atelier_Treasure_Hunter_FR_alpha13.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files+['manifest_files.json']:z.write(r/f,f)
with zipfile.ZipFile(archive) as z:z.extractall('work/package_check_alpha13')
print('Packaged',archive.stat().st_size)
