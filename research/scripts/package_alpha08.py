import json,hashlib,shutil,zipfile
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
p=json.loads((r/'projet_fr.json').read_text(encoding='utf-8'));rom=Path('work/treasure_hunter_fr_alpha08.sfc')
counts={family:sum(bool(x['french']) for x in p['entries']+p['assets'] if x.get('family')==family) for family in ['events','inventory','battle_units','abilities','menu_messages']}
assert counts==dict(events=939,inventory=403,battle_units=101,abilities=80,menu_messages=30)
assert all(x['status']=='draft' for x in p['entries']+p['assets'] if x['french'])
assert sha(rom)==json.loads((r/'verification_construction.json').read_text())['built_sha256']
e=json.loads((r/'verification_editeur.json').read_text(encoding='utf-8'));assert all(sha(r/f)==h for f,h in e['files_sha256'].items())
f=r/'LIRE_MOI.txt';s=f.read_text(encoding='utf-8').replace('ALPHA 0.7','ALPHA 0.8').replace('1 308 champs','1 553 champs').replace('694 répliques, dont 79 passages de tutoriel','939 répliques, dont 116 passages de tutoriel').replace('Tutoriels : 79 répliques','Tutoriels : 116 répliques').replace('treasure_hunter_fr_alpha07.ips','treasure_hunter_fr_alpha08.ips')
start=s.index('- Alpha 0.7 :');end=s.index('- Les anciens diagnostics',start)
s=s[:start]+'''- Alpha 0.8 : ouverture exécutée sur 10 000 images. Trois nouvelles
  répliques ont été contrôlées dans un dialogue de diagnostic, dont une
  insertion native du nom du piège. Leurs scènes d'origine restent à revoir.
- Les essais de l'alpha 0.7 ont couvert les 34 paires distinctes de noms et
  descriptions de compétences dans des listes chargées en mémoire. Les sorts
  étaient portés par Red uniquement pour contrôler le texte, sans valider
  leur propriétaire réel, leur apprentissage ni leurs effets en combat.
- Les essais d'inventaire de l'alpha 0.6 avaient vérifié huit objets, ainsi
  que l'équipement et le don. Ils restent limités à cette version de test.
'''+s[end:];f.write_text(s,encoding='utf-8')
f=r/'notes_techniques.txt';s=f.read_text(encoding='utf-8').replace('NOTES TECHNIQUES ALPHA 0.7','NOTES TECHNIQUES ALPHA 0.8');s+='''
ALPHA 0.8 — COURONNE, MONTAGNE ET MIO
245 nouvelles répliques : frères Signifié/Signifiant, Couronne noire,
entraînements de montagne, tour de Mio et suite de la pyramide.
Signifié est l'aîné, Signifiant le cadet (兄/弟), à l'inverse de l'anglais.
Plusieurs consignes concernent la victoire sur l'illusion du maître SANS
vaincre ses monstres, et non l'interdiction de les toucher. D0AE81F indique
que les ennemis sont confus ; la version anglaise avait inversé les rôles.
Les conseils d'alignement concernent les ennemis, pas les alliés ; l'éjecteur
projette et ne tue pas ; les soins magiques ne ressuscitent pas.
Hel se présente comme Hel Astaroth ; ce nom complet figure au glossaire de
B086, tandis que son libellé de combat reste Hel. La Couronne noire est le
choix français pour ダーククラウン. Mio voit le voyage dans son urne, elle
ne le prédit pas ; une seule personne l'appelle par son prénom, détail de
l'anglais corrigé. Les ajouts anglais sur le retrait de vêtements et les
actes insinués ne sont pas repris quand ils sont absents du japonais.
64 glyphes de référence ont été inspectés, avec des doublons de lecture.
Attention : 284 est 毎 (chaque), et non 愛. La comparaison de 毎日 (FA84 F2)
avec 愛 (F9 5C, code 15C) a permis de rejeter cette mauvaise lecture avant
publication. Les sources japonaises courantes ont été rafraîchies.
Les trois diagnostics français ne prouvent pas le déroulement des scènes
originales : ils utilisent le cadre initial de deux lignes pour le lecteur.
''';f.write_text(s,encoding='utf-8')
d=json.loads((r/'etat_projet.json').read_text(encoding='utf-8'));d.update(version='alpha 0.8',built_rom_sha256=sha(rom),total_french_drafts=1553);d['dialogs'].update(french_drafts=939,tutorials_classified=116);d['abilities']['renderer_validation']='Targeted alpha07 evidence: all 34 distinct name/description pairs viewed in native scrolling menus with WRAM fixtures; no natural learning or combat validation.';(r/'etat_projet.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
tests=[]
for run,frames,observation in [
 ('alpha08_opening_final',[3100,3600,9000],'Opening reaches declared 10000-frame end; sampled French opening dialogs fit.'),
 ('alpha08_trap_dialog',[3100],'Diagnostic displays Piège fétide pue ! Attaque les ennemis confus ! using the native F8:1696 name reader.'),
 ('alpha08_hel_dialog',[3100],'Diagnostic displays Je suis Hel Astaroth ! on one line.'),
 ('alpha08_mio_dialog',[3100],'Diagnostic displays Mio name and title on two lines without observed overflow.')]:
 folder=Path('work/emulation')/run;m=json.loads((folder/'run_manifest.json').read_text());assert m['exit_code']==0 and int(m['completed_frames'])==m['expected_frames']
 if run=='alpha08_opening_final':assert m['rom_sha256']==sha(rom)
 tests.append(dict(run=run,manifest=m,frames_sha256={str(n):sha(folder/f'frame{n:05d}.png') for n in frames},visual_observation=observation))
report=dict(version='alpha08',base_build_sha256=sha(rom),project_sha256=sha(r/'projet_fr.json'),tests=tests,limitations='Opening and diagnostic dialog readers only. Diagnostic ROMs replace the initial dialog entry; they do not prove original-scene behavior. Earlier inventory/skill tests apply to their explicitly versioned builds. Other text paths, graphics, full playthrough and final editorial review remain incomplete.')
(r/'verification_emulation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for run,n,out in [('alpha08_opening_final',3100,'apercu_intro_fr.png'),('alpha08_trap_dialog',3100,'apercu_dialogue_piege_fr.png'),('alpha08_mio_dialog',3100,'apercu_lecture_mio_fr.png')]:shutil.copyfile(Path('work/emulation')/run/f'frame{n:05d}.png',r/out)
files=['LIRE_MOI.txt','CREDITS.txt','Lancer_editeur.cmd','notes_techniques.txt','etat_projet.json','inventaire_roms.json','thg_tool.py','thg_codec.py','thg_project.py','thg_editor.py','projet_fr.json','jp_characters.json','dialog_source_roots.json','observed_short_roots.json','dialog_categories.json','treasure_hunter_fr_alpha08.ips','treasure_hunter_fr_alpha08.build.json','verification_construction.json','verification_editeur.json','verification_emulation.json','apercu_intro_fr.png','apercu_dialogue_piege_fr.png','apercu_lecture_mio_fr.png']
manifest={f:sha(r/f) for f in files};(r/'manifest_files.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
archive=r/'Atelier_Treasure_Hunter_FR_alpha08.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files+['manifest_files.json']:z.write(r/f,f)
with zipfile.ZipFile(archive) as z:z.extractall('work/package_check_alpha08')
print(archive,archive.stat().st_size,'octets')
