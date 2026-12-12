from pathlib import Path
import hashlib,json,shutil,zipfile
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rom=Path('work/treasure_hunter_fr_alpha24_candidate.sfc');h=sha(rom)
for name in ['verification_construction.json','verification_graphismes.json','verification_lieux.json','verification_titre.json','verification_credits.json','verification_interface.json','verification_reglages.json','verification_personnalisation.json']:assert json.loads((r/name).read_text(encoding='utf-8'))['built_sha256']==h,name
editor=json.loads((r/'verification_editeur.json').read_text(encoding='utf-8'));assert len(editor['checks'])==42 and all(sha(r/n)==v for n,v in editor['files_sha256'].items())
p=r/'etat_projet.json';d=json.loads(p.read_text(encoding='utf-8'));d.update(version='alpha 0.24',built_rom_sha256=h,total_french_drafts=3516);d['menus'].update(extracted_entries=64,records=64,french_drafts=63);d['settings_graphics']['customization_commands_fully_translated']=True;d['controller_customization']=dict(fields=5,labels=['VALIDER','ATTAQUE','COURSE','ANNULER','TERMINER'],native_binding_swap_and_exit_verified=True,persistence_after_restart_verified=False,full_gameplay_effects_verified=False);p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=r/'LIRE_MOI.txt';s=p.read_text(encoding='utf-8').replace('ALPHA 0.23','ALPHA 0.24',1).replace('3 511 champs','3 516 champs').replace('treasure_hunter_fr_alpha23.ips','treasure_hunter_fr_alpha24.ips').replace('32 messages natifs et 26 champs graphiques','32 messages natifs et 31 champs graphiques').replace('les commandes principales et onze pour les réglages. Le message zéro reste intact.','les commandes principales, onze pour les réglages et cinq pour la\n  personnalisation des touches. Le message zéro reste intact.').replace('La personnalisation contient encore des commandes anglaises à traiter.','En alpha 0.23, les commandes de personnalisation restaient en anglais.');s+='''
ALPHA 0.24 — PERSONNALISATION DES TOUCHES
Cinq champs U015 à U019 ajoutés dans Menus / Messages : VALIDER, ATTAQUE,
COURSE, ANNULER et TERMINER. Les mots complets tiennent dans leur fenêtre.
MENU 1 et MENU 2 retrouvent la distinction présente dans la version japonaise.
MENU partage son libellé avec le réglage du curseur ; les chiffres sont natifs.
TERMINER se retouche séparément de MÉMOIRE dans les réglages.
Une réaffectation de touche puis TERMINER ont été contrôlés en émulation :
les affectations et l'état final correspondent au même essai sur l'alpha23.
La persistance après redémarrage et tous les effets en jeu restent à vérifier.
''';p.write_text(s,encoding='utf-8')
p=r/'notes_techniques.txt';p.write_text(p.read_text(encoding='utf-8')+'''
Alpha24 : U015–U019 et flux privé de personnalisation83:D43F..D475 inclus.
La borne exclusive est1D476 pour protéger également le dernier FF.
Allocateur partagé banque83 ; seuls les opérandes15518/1551D sont modifiés.
Les routines d'échange d'affectations, de sortie et d'icônes restent intactes.
Extensions de police4B,84,87,68,6C,8A,E0 : tuiles initialement vides.
Leurs références statiques originales sont redirigées sur les cases vides64/74.
L'action de fin n'utilise plus la même zone que MÉMOIRE : une retouche isolée
de TERMINER redirige les curseurs sur la zone MEMORY existante, préservée.
Le flux conserve les coordonnées des actions et remplit les cellules libres.
Les autres consommateurs des fragments graphiques nécessitent une couverture
plus large ; ces contrôles ne constituent pas une certification du jeu complet.
''',encoding='utf-8')
for ext in ['ips','build.json']:shutil.copyfile(Path('work/treasure_hunter_fr_alpha24_candidate.'+ext),r/('treasure_hunter_fr_alpha24.'+ext))
for dest,run,frame in [('apercu_personnalisation_fr.png','alpha24_custom_integrated','frame25200.png'),('apercu_reglages_fr.png','alpha24_config_integrated','frame25200.png'),('apercu_menu_fr.png','alpha24_main_menu','frame25200.png'),('apercu_titre_fr.png','alpha24_credit_text_final','frame02400.png')]:shutil.copyfile(Path('work/emulation')/run/frame,r/dest)
runs=[]
for name in ['alpha24_main_menu','alpha24_inventory','alpha24_credit_text_final','alpha24_credit_text_up','alpha24_config_integrated','alpha24_custom_integrated','alpha24_toggle_integrated','alpha24_custom_rebind']:
 m=json.loads((Path('work/emulation')/name/'run_manifest.json').read_text());assert m['rom_sha256']==h and m['exit_code']==0;runs.append(dict(run=name,manifest=m))
(r/'verification_emulation.json').write_text(json.dumps(dict(version='alpha24',base_build_sha256=h,native_runs=runs,limitations=['Targeted title, menu, settings, binding swap/exit and seeded-inventory checks only.','Earlier play/save evidence retains its original version scope. Full game remains incomplete.','Binding persistence across restart and all gameplay effects remain unverified.']),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
files=[n.replace('alpha23.','alpha24.') for n in json.loads((r/'manifest_files.json').read_text())]
for n in ['verification_personnalisation.json','apercu_personnalisation_fr.png']:
 if n not in files:files.append(n)
(r/'manifest_files.json').write_text(json.dumps({n:sha(r/n) for n in files},indent=2)+'\n',encoding='utf-8')
archive=r/'Atelier_Treasure_Hunter_FR_alpha24.zip';assert not archive.exists()
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for n in files+['manifest_files.json']:z.write(r/n,n)
with zipfile.ZipFile(archive) as z:z.extractall('work/package_check_alpha24')
print('Packaged',len(files),'payload files;',archive.stat().st_size,'bytes; ROM',h)
