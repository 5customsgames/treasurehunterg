import json,hashlib,shutil,zipfile
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
p=json.loads((r/'projet_fr.json').read_text(encoding='utf-8'));rom=Path('work/treasure_hunter_fr_alpha06.sfc')
counts={family:sum(bool(x['french']) for x in p['entries']+p['assets'] if x.get('family')==family) for family in ['events','inventory','battle_units','abilities','menu_messages']}
assert counts==dict(events=622,inventory=403,battle_units=101,abilities=80,menu_messages=30)
assert sha(rom)==json.loads((r/'verification_construction.json').read_text())['built_sha256']
e=json.loads((r/'verification_editeur.json').read_text(encoding='utf-8'));assert all(sha(r/f)==h for f,h in e['files_sha256'].items())
f=r/'LIRE_MOI.txt';s=f.read_text(encoding='utf-8').replace('ALPHA 0.5','ALPHA 0.6').replace('1 126 champs','1 236 champs').replace('513 répliques, dont 60 passages de tutoriel','622 répliques, dont 65 passages de tutoriel').replace('Tutoriels : 60 répliques','Tutoriels : 65 répliques').replace('29 messages natifs','30 messages natifs').replace('Menus : 30 entrées natives','Menus : 31 entrées natives').replace('dont 29 brouillons','dont 30 brouillons').replace('629 champs','630 champs').replace('treasure_hunter_fr_alpha05.ips','treasure_hunter_fr_alpha06.ips')
start=s.index('- Alpha 0.5 :');end=s.index('- Les anciens diagnostics',start)
s=s[:start]+'''- Alpha 0.6 : ouverture exécutée sur 10 000 images. Inventaire réel rempli
  de huit objets pour un test en mémoire : noms, descriptions et défilement
  français vérifiés ; USE équipe la dague, HAND la donne à Blue. Le message
  de destinataire est aussi en français. Ce test n'établit pas l'obtention
  naturelle des objets et ne couvre pas tous les équipements/compétences.
'''+s[end:];f.write_text(s,encoding='utf-8')
f=r/'notes_techniques.txt';s=f.read_text(encoding='utf-8').replace('NOTES TECHNIQUES ALPHA 0.5','NOTES TECHNIQUES ALPHA 0.6');s+='''
ALPHA 0.6 — LETTRE DE BROWN ET INVENTAIRE REMPLI
109 nouvelles répliques, principalement salle des aventures et lettre de Brown.
622 événements en brouillon au total, dont 65 tutoriels. Glyphes japonais
supplémentaires lus dans la police, notamment 翼の乙女 (jeune fille ailée),
秘密 (secret), 世界樹 (Arbre-Monde) et 暗黒 (ténèbres). L'ancien brouillon
noir et blanc du jeu de grenouilles a été corrigé : Croâ-Croâ des ténèbres.
M030.message : aide du don observée à CPU 9C:FD8A (PC 0E7D8A), hors table.
Pointeur japonais non aligné. Relais natif sur place, variable F8:14 conservée.
Le catalogue compte 630 champs de tables, dont 31 messages (30 brouillons).

Routine native d'ajout d'objet : 80:FD34 -> 82:E475, bague précise 82:E4A7.
Table des décalages de sacs à PC 015B6E : 00 14 28 3C 50.
Compteurs WRAM 7E1C30..34 ; objets à 7E1C36 + décalage ; états à 7E1CAE.
Le diagnostic initialise seulement huit objets et leurs états dans le sac de
Red. Il n'est pas distribué dans le patch et ne simule pas leur obtention.
USE équipe la dague : compteur 8 et liste inchangés, état initial 00 -> 80,
libellé rouge dans le menu. HAND signifie donner : Red 8 -> 7, Blue 1 -> 2,
objet 02 ajouté après l'objet 01 préexistant de Blue. Un premier diagnostic
portait un nom inventory_equip trompeur pour HAND ; il a été remplacé par
les cas distincts alpha06_use_final et alpha06_give_final et n'est pas une
preuve d'équipement. Les traces mémoire séparent explicitement ces effets.
Les libellés graphiques USE/HAND/TOSS/DROP et divers en-têtes sont encore
anglais/japonais ; les écrans de compétences et tous les équipements restent
à parcourir. Ces essais n'établissent pas une compatibilité générale des sauvegardes.
''';s=s.replace('bague précise','sac précis');f.write_text(s,encoding='utf-8')
d=json.loads((r/'etat_projet.json').read_text(encoding='utf-8'));d.update(version='alpha 0.6',built_rom_sha256=sha(rom),total_french_drafts=1236);d['dialogs'].update(french_drafts=622,tutorials_classified=65);d['menus'].update(extracted_entries=31,french_drafts=30);d['inventory']['renderer_validation']='Eight WRAM-seeded items displayed; native equip and give checked; not exhaustive.';(r/'etat_projet.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
tests=[]
for run,frames,observation in [
 ('alpha06_opening_published',[3100,3600,9000,10000],'Opening reaches 10000 frames; sampled French opening dialogs fit.'),
 ('alpha06_scan_final',[22200,22300,22400,22500,22700,22800,22900,23000],'Actual inventory displays eight seeded French names/descriptions while scrolling without observed overflow.'),
 ('alpha06_use_final',[22500,22700],'Native USE equips dagger: label turns red, item status becomes 80, list/count unchanged.'),
 ('alpha06_give_final',[22500,22700],'Native HAND gives dagger to Blue; French recipient prompt visible and memory confirms item transfer.')]:
 folder=Path('work/emulation')/run;m=json.loads((folder/'run_manifest.json').read_text());assert m['exit_code']==0 and int(m['completed_frames'])==m['expected_frames'] and m['rom_sha256']==sha(rom)
 tests.append(dict(run=run,manifest=m,frames_sha256={str(n):sha(folder/f'frame{n:05d}.png') for n in frames},visual_observation=observation))
report=dict(version='alpha06',base_build_sha256=sha(rom),project_sha256=sha(r/'projet_fr.json'),tests=tests,inventory_evidence='verification_inventaire.json',limitations='Targeted opening and eight-item WRAM fixture only. Natural item acquisition, all other equipment/skills, new dialog original scenes, graphics and full playthrough remain unverified.')
(r/'verification_emulation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for run,n,out in [('alpha06_opening_published',3100,'apercu_intro_fr.png'),('alpha06_scan_final',22900,'apercu_inventaire_fr.png'),('alpha06_use_final',22700,'apercu_equiper_fr.png'),('alpha06_give_final',22500,'apercu_donner_fr.png')]:shutil.copyfile(Path('work/emulation')/run/f'frame{n:05d}.png',r/out)
files=['LIRE_MOI.txt','CREDITS.txt','Lancer_editeur.cmd','notes_techniques.txt','etat_projet.json','inventaire_roms.json','thg_tool.py','thg_codec.py','thg_project.py','thg_editor.py','projet_fr.json','jp_characters.json','dialog_source_roots.json','observed_short_roots.json','dialog_categories.json','treasure_hunter_fr_alpha06.ips','treasure_hunter_fr_alpha06.build.json','verification_construction.json','verification_editeur.json','verification_emulation.json','verification_inventaire.json','apercu_intro_fr.png','apercu_inventaire_fr.png','apercu_equiper_fr.png','apercu_donner_fr.png']
manifest={f:sha(r/f) for f in files};(r/'manifest_files.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
archive=r/'Atelier_Treasure_Hunter_FR_alpha06.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files+['manifest_files.json']:z.write(r/f,f)
with zipfile.ZipFile(archive) as z:z.extractall('work/package_check_alpha06')
print(archive,archive.stat().st_size,'octets')
