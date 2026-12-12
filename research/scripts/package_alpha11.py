import json,hashlib,shutil,zipfile,csv
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rom=Path('work/treasure_hunter_fr_alpha11.sfc');p=json.loads((r/'projet_fr.json').read_text(encoding='utf-8'));assert len(p['entries'])==2776 and sum(bool(x['french']) for x in p['entries']+p['assets'])==2266
assert sha(rom)==json.loads((r/'verification_construction.json').read_text())['built_sha256']
e=json.loads((r/'verification_editeur.json').read_text(encoding='utf-8'));assert all(sha(r/f)==h for f,h in e['files_sha256'].items())
tests=[]
for run,frames in [('alpha11_opening_final',[3100,3600,9000]),('alpha11_casino_prompt_final',[3100])]:
 f=Path('work/emulation')/run;m=json.loads((f/'run_manifest.json').read_text());assert m['exit_code']==0 and int(m['completed_frames'])==m['expected_frames']
 if 'opening' in run:assert m['rom_sha256']==sha(rom)
 tests.append(dict(run=run,manifest=m,frames_sha256={str(n):sha(f/f'frame{n:05d}.png') for n in frames}))
f=Path('work/emulation/alpha11_casino_prompt_final');rows=list(csv.DictReader((f/'fe_trace.tsv').open(),delimiter='\t'));a=next(i for i,x in enumerate(rows) if x['stage']=='before_FE');before,after=rows[a:a+2];assert before['flags']=='03' and after['flags']=='01' and before['address']==after['address'];fe=dict(before=before,after=after,trace_sha256=sha(f/'fe_trace.tsv'))
report=dict(version='alpha11',base_build_sha256=sha(rom),project_sha256=sha(r/'projet_fr.json'),tests=tests,native_fe=fe,limitations='Opening and one diagnostic FE question with native choice helper only. Diagnostic calls the casino helper B6:F5C5 after the initial dialogue event; natural casino acceptance/refusal branches and minigames not exercised. Earlier inventory/skills and English/French FE comparison apply to explicitly versioned earlier builds. Full script, graphics, full playthrough and final editorial review incomplete. Native Yes/No choice labels remain English.')
(r/'verification_emulation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
f=r/'LIRE_MOI.txt';s=f.read_text(encoding='utf-8').replace('ALPHA 0.10','ALPHA 0.11',1).replace('2 008 champs','2 266 champs').replace('1 394 répliques, dont 116 passages de tutoriel','1 652 répliques, dont 125 passages de tutoriel').replace('2 759 racines candidates','2 776 racines candidates').replace('Tutoriels : 116 répliques','Tutoriels : 125 répliques').replace('alpha10.ips','alpha11.ips');s+='''
ALPHA 0.11
258 champs français supplémentaires : conversations nocturnes, port, soins
de Baleine, casino et fées. Neuf consignes du casino sont dans Tutoriels.
17 questions ou suites terminées par FE ont été ajoutées à l'extraction.
Le générateur préserve FE comme FF, ainsi que l'événement qui suit.
L'éditeur affiche ces entrées dans leurs catégories normales de dialogue.
Les autres candidats FE restent à examiner : ce n'est pas une extraction
exhaustive du jeu. L'ouverture et une question FE du casino ont été testées
sur cette version. Le diagnostic appelle aussi le menu de choix natif ;
les branches réelles du casino et les mini-jeux restent à parcourir.
Les libellés Yes/No du choix restent en anglais et sont à traiter.
''';f.write_text(s,encoding='utf-8')
f=r/'notes_techniques.txt';s=f.read_text(encoding='utf-8').replace('NOTES TECHNIQUES ALPHA 0.10','NOTES TECHNIQUES ALPHA 0.11');s+='''
ALPHA 0.11 — QUESTIONS FE
Le lecteur natif 84:E3C8 compare FE ; 84:E3DB efface le bit02 de 18C0
avant la sortie commune 84:E3E0. Les traces EN/FR d'un diagnostic précédent
ont confirmé les mêmes drapeaux 03 vers 01 à l'adresse originale 9E:B5D4.
Sur le build livré, la question F338A atteint aussi FE avec 03 vers 01.
Aucun octet d'événement suivant n'est déplacé. Une régression couvre un
slot FE de quatre octets relocalisé via le dictionnaire natif.
Le scanner accepte FE et FF mais le manifeste autorise seulement les
racines revues. 17 racines FE sont incluses ; la liste de candidats bruts
contient aussi des suffixes de dictionnaire et des données non textuelles.
F38F9 (Next...) est encore exclu par le seuil des racines courtes, faute
de preuve de déclenchement dans la scène. Les conditions de choix réelles
restent à vérifier. Les candidats et compteurs ne prouvent pas l'exhaustivité.
''';f.write_text(s,encoding='utf-8')
f=r/'etat_projet.json';d=json.loads(f.read_text(encoding='utf-8'));d.update(version='alpha 0.11',built_rom_sha256=sha(rom),total_french_drafts=2266,dialog_candidates=2776);d['dialogs'].update(french_drafts=1652,tutorials_classified=125,curated_fe_entries=17);f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for run,n,out in [('alpha11_opening_final',3100,'apercu_intro_fr.png'),('alpha11_casino_prompt_final',3100,'apercu_casino_fr.png')]:shutil.copyfile(Path('work/emulation')/run/f'frame{n:05d}.png',r/out)
files=['LIRE_MOI.txt','CREDITS.txt','Lancer_editeur.cmd','notes_techniques.txt','etat_projet.json','inventaire_roms.json','thg_tool.py','thg_codec.py','thg_project.py','thg_editor.py','projet_fr.json','jp_characters.json','dialog_source_roots.json','observed_short_roots.json','dialog_categories.json','treasure_hunter_fr_alpha11.ips','treasure_hunter_fr_alpha11.build.json','verification_construction.json','verification_editeur.json','verification_emulation.json','apercu_intro_fr.png','apercu_casino_fr.png']
(r/'manifest_files.json').write_text(json.dumps({f:sha(r/f) for f in files},indent=2)+'\n',encoding='utf-8')
archive=r/'Atelier_Treasure_Hunter_FR_alpha11.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files+['manifest_files.json']:z.write(r/f,f)
with zipfile.ZipFile(archive) as z:z.extractall('work/package_check_alpha11')
print('Packaged',archive.stat().st_size)
