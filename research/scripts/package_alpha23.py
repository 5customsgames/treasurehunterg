from pathlib import Path
import hashlib,json,shutil,zipfile
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rom=Path('work/treasure_hunter_fr_alpha23_candidate.sfc');h=sha(rom)
for name in ['verification_construction.json','verification_graphismes.json','verification_lieux.json','verification_titre.json','verification_credits.json','verification_interface.json','verification_reglages.json']:assert json.loads((r/name).read_text(encoding='utf-8'))['built_sha256']==h,name
editor=json.loads((r/'verification_editeur.json').read_text(encoding='utf-8'));assert len(editor['checks'])==40 and all(sha(r/n)==v for n,v in editor['files_sha256'].items())
p=r/'etat_projet.json';d=json.loads(p.read_text(encoding='utf-8'));d.update(version='alpha 0.23',date_client='2026-12-07',built_rom_sha256=h,total_french_drafts=3511);d['menus'].update(extracted_entries=59,records=59,french_drafts=58);d['settings_graphics']=dict(fields=11,labels=['CURSEUR','COMBAT','MENU','DÉBUT','MÉMOIRE','TOUCHES','BASE','PERSO','SON','STÉRÉO','MONO'],native_four_option_bits_verified=True,customization_commands_fully_translated=False);p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=r/'LIRE_MOI.txt';s=p.read_text(encoding='utf-8').replace('ALPHA 0.22','ALPHA 0.23',1).replace('État du 6 décembre 2026','État du 7 décembre 2026').replace('3 500 champs','3 511 champs').replace('treasure_hunter_fr_alpha22.ips','treasure_hunter_fr_alpha23.ips');s=s.replace('- Menus : 32 messages natifs et onze champs graphiques : sept pour les\n  sauvegardes/confirmation, quatre pour le titre et ses crédits. Le message zéro reste intact.','- Menus : 32 messages natifs et 26 champs graphiques : sept pour les\n  sauvegardes/confirmation, quatre pour le titre et ses crédits, quatre pour\n  les commandes principales et onze pour les réglages. Le message zéro reste intact.');s+='''
ALPHA 0.23 — RÉGLAGES
Onze champs U004 à U014 ajoutés dans Menus / Messages : CURSEUR, COMBAT,
MENU, DÉBUT, MÉMOIRE, TOUCHES, BASE, PERSO, SON, STÉRÉO et MONO.
DÉBUT replace le curseur à sa position initiale ; MÉMOIRE conserve sa position.
Les quatre réglages répondent aux directions dans les contrôles natifs ciblés.
TOUCHES partage ses 24 premiers pixels avec les lignes de personnalisation :
le texte fourni y affiche TOUCHE au singulier. Toute retouche doit conserver
un début lisible sur 24 pixels ; l'éditeur rappelle cet usage partagé.
La personnalisation contient encore des commandes anglaises à traiter.
Les contrôles ciblés ne certifient pas tous les écrans ni le parcours complet.
''';p.write_text(s,encoding='utf-8')
p=r/'notes_techniques.txt';p.write_text(p.read_text(encoding='utf-8')+'''
Alpha23 : réglages U004–U014 dans la même police 2bpp DF89BE.
Le flux source83:D3F5 est reconstruit dans l'allocateur partagé de banque83.
Seuls les opérandes155D9/155DE du pointeur changent ; banque et code conservés.
Les sources de réglage et de personnalisation1D3F5..1D475 sont réservées,
y compris leurs terminateurs FF, avant toute allocation de message court.
La quatrième case de CURSEUR utilise la case vide4F ; les références statiques
originales4F/5F conservent leurs pixels via les cases vides64/74.
La couverture des autres chemins et des anciens flux graphiques reste à étendre.
Correction de lecture de la petite police anglaise : SAVE (pas SHOW),
DASH (pas CASH). Le japonais confirme le sens mémoriser pour les curseurs.
''',encoding='utf-8')
for ext in ['ips','build.json']:shutil.copyfile(Path('work/treasure_hunter_fr_alpha23_candidate.'+ext),r/('treasure_hunter_fr_alpha23.'+ext))
for dest,run,frame in [('apercu_reglages_fr.png','alpha23_config_integrated','frame25200.png'),('apercu_menu_fr.png','alpha23_main_menu','frame25200.png'),('apercu_titre_fr.png','alpha23_credit_text_final','frame02400.png')]:shutil.copyfile(Path('work/emulation')/run/frame,r/dest)
runs=[]
for name in ['alpha23_main_menu','alpha23_inventory','alpha23_credit_text_final','alpha23_credit_text_up','alpha23_config_integrated','alpha23_custom_integrated','alpha23_toggle_integrated']:
 m=json.loads((Path('work/emulation')/name/'run_manifest.json').read_text());assert m['rom_sha256']==h and m['exit_code']==0;runs.append(dict(run=name,manifest=m))
(r/'verification_emulation.json').write_text(json.dumps(dict(version='alpha23',base_build_sha256=h,native_runs=runs,limitations=['Targeted title, menu, settings and seeded-inventory checks only.','Earlier play/save evidence retains its original version scope. Full game remains incomplete.','Controller customization actions still include English.']),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
files=[n.replace('alpha22.','alpha23.') for n in json.loads((r/'manifest_files.json').read_text())]
for n in ['verification_reglages.json','apercu_reglages_fr.png']:
 if n not in files:files.append(n)
(r/'manifest_files.json').write_text(json.dumps({n:sha(r/n) for n in files},indent=2)+'\n',encoding='utf-8')
archive=r/'Atelier_Treasure_Hunter_FR_alpha23.zip';assert not archive.exists()
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for n in files+['manifest_files.json']:z.write(r/n,n)
with zipfile.ZipFile(archive) as z:z.extractall('work/package_check_alpha23')
print('Packaged',len(files),'payload files;',archive.stat().st_size,'bytes; ROM',h)
