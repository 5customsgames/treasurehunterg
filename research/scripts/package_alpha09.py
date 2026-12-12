import json,hashlib,csv,shutil,zipfile
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rom=Path('work/treasure_hunter_fr_alpha09.sfc');p=json.loads((r/'projet_fr.json').read_text(encoding='utf-8'))
assert sum(bool(x['french']) for x in p['entries']+p['assets'])==1637
assert sha(rom)==json.loads((r/'verification_construction.json').read_text())['built_sha256']
tests=[]
for run,frames in [('alpha09_opening_published',[3100,3600,9000]),('alpha09_fruit_nested_final',[3100]),('alpha09_fruits_final',[22200,22300,22400,22500,22700,22800,22900,23000,23100]),('alpha09_widths_final',[22200,22300,22400,22500])]:
 f=Path('work/emulation')/run;m=json.loads((f/'run_manifest.json').read_text());assert m['exit_code']==0 and int(m['completed_frames'])==m['expected_frames']
 if 'nested' not in run:assert m['rom_sha256']==sha(rom)
 tests.append(dict(run=run,manifest=m,frames_sha256={str(n):sha(f/f'frame{n:05d}.png') for n in frames}))
for run,count,ids in [('alpha09_fruits_final',9,'5F6061626364656672'),('alpha09_widths_final',4,'5B778387')]:
 rows=list(csv.DictReader((Path('work/emulation')/run/'inventory_trace.tsv').open(),delimiter='\t'))
 assert rows and all(int(x['count'])==count and x['items'].startswith(ids) for x in rows)
report=dict(version='alpha09',base_build_sha256=sha(rom),project_sha256=sha(r/'projet_fr.json'),tests=tests,limitations='Opening, native inventory layout with WRAM fixtures and one diagnostic nested-name reader only. Mixed key items on Red are layout fixtures, not ownership or acquisition evidence. No item effects or original new scenes validated; full translation and playthrough remain incomplete.')
(r/'verification_emulation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
(r/'verification_inventaire.json').write_text(json.dumps(dict(version='alpha09',build_sha256=sha(rom),checks=['Nine fruit/urn names and descriptions viewed with stable fixture IDs','Four formerly overwide inventory names viewed with stable fixture IDs','100px Fruit de vitesse visibly clipped; inventory validation now rejects above 96px','Short display labels retain full canonical glossary names'],tests=tests[2:],limitations=report['limitations']),indent=2)+'\n',encoding='utf-8')
f=r/'LIRE_MOI.txt';s=f.read_text(encoding='utf-8').replace('ALPHA 0.8','ALPHA 0.9').replace('1 553 champs','1 637 champs').replace('939 répliques','1 023 répliques').replace('alpha08.ips','alpha09.ips');s+='''
ALPHA 0.9
84 nouvelles répliques autour de Babel et de ses habitants, revues avec le
japonais. Les fruits spéciaux (実) sont distingués des graines ordinaires
(タネ). Les termes esprit, fée et arme psychique ont été corrigés.
Les noms d'inventaire sont limités à 96 pixels : une coupure réelle à
100 pixels a été observée puis corrigée. Les compétences gardent leur
limite propre de 100 pixels. Le glossaire conserve les noms complets.
Treize noms et descriptions ont été contrôlés dans l'inventaire natif
avec des objets chargés en mémoire pour ces essais. Cela ne valide ni
leur acquisition naturelle, ni leurs effets, ni les nouvelles scènes.
L'ouverture et une insertion native de nom de fruit ont aussi été testées.
''';f.write_text(s,encoding='utf-8')
f=r/'notes_techniques.txt';s=f.read_text(encoding='utf-8').replace('NOTES TECHNIQUES ALPHA 0.8','NOTES TECHNIQUES ALPHA 0.9');s+='''
ALPHA 0.9 — BABEL ET INVENTAIRE
84 dialogues supplémentaires ; corrections JP : 博士, 兵士, 騎士,
妖精, 精霊, 精神性, 異常, 言葉. Le docteur est un génie, pas un ange.
Les marchands vendent du pétrole, pas des drogues. Monsieur Baleine
localise クジラさん. Les fruits de statistiques se distinguent des graines.
Limite réelle de nom d'inventaire : 96px, contre 100px pour compétences.
Fruit véloce, Potion SP D, Poupée blessée, Crist. Goganba, Œil pyramidal
ont été contrôlés à l'écran. Les noms complets restent dans le glossaire.
Le diagnostic F8:1661 affiche Fruit d'épée sans prouver un gain d'objet.
''';f.write_text(s,encoding='utf-8')
f=r/'etat_projet.json';d=json.loads(f.read_text(encoding='utf-8'));d.update(version='alpha 0.9',built_rom_sha256=sha(rom),total_french_drafts=1637);d['dialogs']['french_drafts']=1023;d['inventory']['renderer_validation']='Alpha09: thirteen WRAM-seeded names/descriptions viewed, inventory width limit corrected to 96px; no natural acquisition or effects validation.';f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for run,n,out in [('alpha09_opening_published',3100,'apercu_intro_fr.png'),('alpha09_fruit_nested_final',3100,'apercu_fruit_dialogue_fr.png'),('alpha09_widths_final',22500,'apercu_inventaire_fr.png')]:shutil.copyfile(Path('work/emulation')/run/f'frame{n:05d}.png',r/out)
old=json.loads((r/'manifest_files.json').read_text());files=[f.replace('alpha08','alpha09') for f in old if f not in ['apercu_dialogue_piege_fr.png','apercu_lecture_mio_fr.png']]+['verification_inventaire.json','apercu_fruit_dialogue_fr.png','apercu_inventaire_fr.png']
(r/'manifest_files.json').write_text(json.dumps({f:sha(r/f) for f in files},indent=2)+'\n',encoding='utf-8')
archive=r/'Atelier_Treasure_Hunter_FR_alpha09.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files+['manifest_files.json']:z.write(r/f,f)
with zipfile.ZipFile(archive) as z:z.extractall('work/package_check_alpha09')
print('Packaged',archive.stat().st_size)
