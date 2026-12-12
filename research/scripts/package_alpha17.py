from pathlib import Path
import json,shutil,hashlib,zipfile
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rom=Path('work/treasure_hunter_fr_alpha17_candidate.sfc');archive=r/'Atelier_Treasure_Hunter_FR_alpha17.zip';assert not archive.exists()
p=json.loads((r/'projet_fr.json').read_text(encoding='utf-8'));assert len(p['entries'])==2777 and sum(bool(x['french']) for x in p['entries']+p['assets'])==3390
assert sha(rom)==json.loads((r/'verification_construction.json').read_text())['built_sha256']
e=json.loads((r/'verification_editeur.json').read_text(encoding='utf-8'));assert all(sha(r/f)==h for f,h in e['files_sha256'].items())
for ext in ['ips','build.json']:shutil.copyfile(Path('work/treasure_hunter_fr_alpha17_candidate.'+ext),r/('treasure_hunter_fr_alpha17.'+ext))
tests=[]
for name,frames in [('alpha17_opening_final',[3100,3600,9000]),('alpha17_f818_probe',[3100]),('alpha17_f818_wide',[3100])]:
 d=Path('work/emulation')/name;m=json.loads((d/'run_manifest.json').read_text());assert m['exit_code']==0 and int(m['completed_frames'])==m['expected_frames']
 if 'opening' in name:assert m['rom_sha256']==sha(rom)
 tests.append({'run':name,'manifest':m,'frames_sha256':{str(n):sha(d/f'frame{n:05d}.png') for n in frames}})
report={'version':'alpha17','base_build_sha256':sha(rom),'project_sha256':sha(r/'projet_fr.json'),'tests':tests,'observations':['Opening sampled at3100/3600/9000','F8:18 French name lookup and return text fit two lines with Fruit d’épée and widest current name Fruit de casque96px'],'limitations':'Initial-frame diagnostic only; original item acquisition, new story scenes, transactions, natural full playthrough unverified. Earlier inventory/skills/choice/name proofs apply to earlier versioned builds. Full extraction, status-message insertion, graphics, places and battle aliasB069 incomplete.'}
(r/'verification_emulation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=r/'LIRE_MOI.txt';s=f.read_text(encoding='utf-8').replace('ALPHA 0.16','ALPHA 0.17',1).replace('2 976 champs','3 390 champs').replace('2 360 répliques','2 774 répliques').replace('130 passages','136 passages').replace('2 778 racines','2 777 racines').replace('Tutoriels : 130','Tutoriels : 136').replace('alpha16.ips','alpha17.ips');s+='''
ALPHA 0.17
414 répliques supplémentaires : fin des textes narratifs actuellement retenus
et reprise des premières banques. Cela ne certifie pas un script exhaustif.
Le japonais corrige notamment les rôles fée/Gardien, le Cristal de Goganba
qui calme la mer, Jormungand, le commerce et les intentions du Seigneur.
Six conseils supplémentaires sont classés dans Tutoriels.
Les noms variables F8:18 comptent maintenant pour100px dans les contrôles
et la mise en lignes. Deux diagnostics natifs ont vérifié le message
poches pleines avec Fruit d'épée et Fruit de casque. Scène réelle à tester.
Une fausse racine de dialogue a été retirée avec preuve ; trois entrées
illisibles restent candidates. Une table supplémentaire de66 messages
état/combat est recensée dans recherche_messages_etat.json : recherche
uniquement, pas encore proposée comme textes insérables dans l'éditeur.
28 contrôles de construction et24 vérifications de l'éditeur passent.
''';f.write_text(s,encoding='utf-8')
f=r/'notes_techniques.txt';s=f.read_text(encoding='utf-8').replace('NOTES TECHNIQUES ALPHA 0.16','NOTES TECHNIQUES ALPHA 0.17',1);s+='''
ALPHA 0.17
F8:18 ->84:E6D8 lit18DF puis rejointE6E0, commun avecF8:16.
Même lookup inventaire/compétences : réserve100px ; D09E4C1 remis en lignes.
D02F61B exclu : index0F deFB0F à02F619, pas événement. Texte complet
à02F613 appartient à une autre table.66 pointeurs16bits02F565..02F5E7
recensés en EN/JP, routine consommatrice encore non identifiée.
Les dialogues de cette table ne sont pas assimilés aux événements.
La suppression d'une fausse racine ne prouve pas l'exhaustivité du script.
''';f.write_text(s,encoding='utf-8')
f=r/'etat_projet.json';d=json.loads(f.read_text(encoding='utf-8'));d.update(version='alpha 0.17',built_rom_sha256=sha(rom),total_french_drafts=3390,dialog_candidates=2777);d['dialogs'].update(french_drafts=2774,tutorials_classified=136);d['status_messages_research']={'records':66,'editable':False,'consumer_verified':False};f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for name,out in [('alpha17_opening_final','apercu_intro_fr.png'),('alpha17_f818_probe','apercu_nom_variable_fr.png'),('alpha17_f818_wide','apercu_nom_large_fr.png')]:shutil.copyfile(Path('work/emulation')/name/'frame03100.png',r/out)
shutil.copyfile('work/status_messages_research_alpha17.json',r/'recherche_messages_etat.json')
old=json.loads((r/'manifest_files.json').read_text());files=[f.replace('alpha16','alpha17').replace('apercu_suite_courte_fr.png','apercu_nom_variable_fr.png').replace('apercu_apothicaire_fr.png','apercu_nom_large_fr.png') for f in old];files.append('recherche_messages_etat.json')
(r/'manifest_files.json').write_text(json.dumps({f:sha(r/f) for f in files},indent=2)+'\n',encoding='utf-8')
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files+['manifest_files.json']:z.write(r/f,f)
with zipfile.ZipFile(archive) as z:z.extractall('work/package_check_alpha17')
print('Packaged',archive.stat().st_size)
