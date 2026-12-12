import json,hashlib,shutil,zipfile
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rom=Path('work/treasure_hunter_fr_alpha16.sfc');p=json.loads((r/'projet_fr.json').read_text(encoding='utf-8'));assert len(p['entries'])==2778 and len(p['assets'])==632 and sum(bool(x['french']) for x in p['entries']+p['assets'])==2976
assert sha(rom)==json.loads((r/'verification_construction.json').read_text())['built_sha256']
e=json.loads((r/'verification_editeur.json').read_text(encoding='utf-8'));assert all(sha(r/f)==h for f,h in e['files_sha256'].items())
tests=[]
for run,frames in [('alpha16_opening_final',[3100,3600,9000]),('alpha16_short_final',[3100]),('alpha16_medicine_final',[3100])]:
 f=Path('work/emulation')/run;m=json.loads((f/'run_manifest.json').read_text());assert m['exit_code']==0 and int(m['completed_frames'])==m['expected_frames']
 if 'opening' in run:assert m['rom_sha256']==sha(rom)
 tests.append(dict(run=run,manifest=m,frames_sha256={str(n):sha(f/f'frame{n:05d}.png') for n in frames}))
report=dict(version='alpha16',base_build_sha256=sha(rom),project_sha256=sha(r/'projet_fr.json'),tests=tests,observations=['French opening sampled at three frames','Three-byte original FF continuation displays une autre fois. through its native relay','Corrected apothecary wording fits two lines'],limitations='Initial-scene reader diagnostics only. Original scenes, laboratory guard exchange, purchases/sales, full gameplay and final editorial review unverified. Earlier inventory, skills, choice and dynamic-name evidence applies to explicitly versioned earlier builds. Full script, graphics, places and battle alias B069 incomplete.')
(r/'verification_emulation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
f=r/'LIRE_MOI.txt';s=f.read_text(encoding='utf-8').replace('ALPHA 0.15','ALPHA 0.16',1).replace('2 854 champs','2 976 champs').replace('2 238 répliques','2 360 répliques').replace('2 776 racines candidates','2 778 racines candidates').replace('alpha15.ips','alpha16.ips');s+='''
ALPHA 0.16
122 nouvelles répliques : atelier, robots, laboratoire, incendie et départ
de l'Oiseau de fer. Deux suites auparavant exclues sont désormais présentes,
l'une FE et l'autre FF sur trois octets. Les racines courtes autorisées
manuellement sont distinguées des racines réellement observées en émulateur.
Correction importante : le glyphe japonais 1D0 est 薬 (remède), et non 油
(huile, code17C). Onze anciens dialogues sont rectifiés : Galgaga et Galbani
sont apothicaires et le produit protecteur est un baume. L'huile extraite
de la grenouille reste bien de l'huile ; elle permet de préparer un remède.
Le laboratoire contient de la poudre (火薬). Les anciennes versions avaient
une erreur de lecture dans leur référence japonaise sur ces passages.
L'ouverture et deux diagnostics de lecture ont été vérifiés sur le build
livré. Les scènes originales et les effets des échanges restent à tester.
27 contrôles de construction et 24 vérifications de l'éditeur passent.
''';f.write_text(s,encoding='utf-8')
f=r/'notes_techniques.txt';s=f.read_text(encoding='utf-8').replace('NOTES TECHNIQUES ALPHA 0.15','NOTES TECHNIQUES ALPHA 0.16');s+='''
ALPHA 0.16 — COURTES SUITES ET LECTURE 薬
1932F7 FE : garde exige une grenouille prodige (JP167F), pas commune.
194ACE FF : suite again. sur trois octets. reviewed_short_offsets dans le
manifeste autorise cette racine après examen manuel, sans la qualifier
observée. Le constructeur conserve le terminateur et l'événement suivant.
Glyphe1D0薬 comparé visuellement à17C油 ; vue japonaise entière régénérée
avec contrôle de conservation de tous les champs français/statuts/notes.
Onze traductions affectées par l'ancienne confusion sont corrigées ; les
libellés d'inventaire de remèdes étaient déjà corrects. Ne pas remplacer
l'huile de grenouille (17C) par un médicament : elle en est la matière.
Les robots-lapins sont Frankenlapins, le guerrier est Samouraï-tortue.
''';f.write_text(s,encoding='utf-8')
f=r/'etat_projet.json';d=json.loads(f.read_text(encoding='utf-8'));d.update(version='alpha 0.16',built_rom_sha256=sha(rom),total_french_drafts=2976,dialog_candidates=2778);d['dialogs'].update(french_drafts=2360,curated_fe_entries=18,manually_reviewed_short_entries=1);f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for run,n,out in [('alpha16_opening_final',3100,'apercu_intro_fr.png'),('alpha16_short_final',3100,'apercu_suite_courte_fr.png'),('alpha16_medicine_final',3100,'apercu_apothicaire_fr.png')]:shutil.copyfile(Path('work/emulation')/run/f'frame{n:05d}.png',r/out)
old=json.loads((r/'manifest_files.json').read_text());files=[f.replace('alpha15','alpha16').replace('apercu_compagnons_fr.png','apercu_suite_courte_fr.png').replace('apercu_compagnons_modifies_fr.png','apercu_apothicaire_fr.png') for f in old]
(r/'manifest_files.json').write_text(json.dumps({f:sha(r/f) for f in files},indent=2)+'\n',encoding='utf-8');archive=r/'Atelier_Treasure_Hunter_FR_alpha16.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files+['manifest_files.json']:z.write(r/f,f)
with zipfile.ZipFile(archive) as z:z.extractall('work/package_check_alpha16')
print('Packaged',archive.stat().st_size)
