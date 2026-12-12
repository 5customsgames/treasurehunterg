from pathlib import Path
import json,hashlib,shutil
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
p=r/'LIRE_MOI.txt';s=p.read_text(encoding='utf-8').replace('ALPHA 0.19','ALPHA 0.20',1).replace('3 489 champs','3 494 champs').replace('treasure_hunter_fr_alpha19.ips','treasure_hunter_fr_alpha20.ips')
s=s.replace('- Menus : 32 messages natifs et quatre libellés graphiques de sauvegarde /\n  chargement. Le message zéro reste intact pour analyse.', '- Menus : 32 messages natifs et neuf champs graphiques : sept pour les\n  sauvegardes/confirmation, deux pour le titre. Le message zéro reste intact.')
s=s.replace("Les quatre titres/messages G000..G003 utilisent encore une troisième police :\nlettres A–Z/a–z, espaces, ! et ? ; pas d'accents. Les limites propres à chaque\nchamp sont indiquées dans ses notes.", "Les sept champs G000..G006 utilisent une grande police sans accents :\nlettres A–Z/a–z, chiffres, espaces et ponctuation ! ? ' . , & - : . La question\nG004 conserve deux lignes distinctes (7 puis5 caractères). Oui et Non ont\nchacun trois caractères disponibles. Les autres limites sont dans les notes.")
s=s.replace('thg_graphics.py / thg_places.py / thg_lz.py', 'thg_graphics.py / thg_title.py / thg_places.py / thg_lz.py')
s+='''
ÉCRAN TITRE — ALPHA 0.20
NOUVEAU JEU est affiché en entier ; CONTINUE est conservé à la demande de
l’utilisateur, avec ses pixels d’origine. Les deux champs sont éditables dans
Menus (T000/T001). La zone accepte96 pixels de large ; le texte complet
NOUVEAU JEU en utilise87. Les accents français sont admis dans cette police.
La liste de sprites est étendue seulement lorsqu’un texte dépasse64 pixels.
Le curseur, les crédits et les logos restent intacts. Les deux positions du
curseur et l’ouverture depuis une nouvelle sauvegarde ont été contrôlées.
Cela ne certifie pas tous les chemins de chargement ou un parcours intégral.

La confirmation de sauvegarde est désormais éditable : Confir- / mer ?, Oui,
Non. Les deux sélections ont été vues. L’essai mémoire confirme que Non
préserve les trois blocs de sauvegarde ; Oui écrit le premier bloc en gardant
les deux autres intacts. Le préfixe mémoire de travail peut évoluer dans les
deux cas. Aucun fichier de sauvegarde n’est distribué dans l’archive.
'''
p.write_text(s,encoding='utf-8')
p=r/'notes_techniques.txt';s=p.read_text(encoding='utf-8').replace('NOTES TECHNIQUES ALPHA 0.19','NOTES TECHNIQUES ALPHA 0.20',1);s+='''
ALPHA20 — CONFIRMATION ET TITRE
G004 : lignes basses1884/1906, largeurs7/5 ; G005 Oui1898,3cases ; G006
Non1918,3cases dont une tuile source vierge vérifiée avant le bord. La grande
police existante possède chiffres290..299,?29A,!29B,apostrophe315,point316,
virgule317,&318,tiret31A,deux-points31B (indices de tuiles basses).

Titre : ressource DFBC55, PC2FBC55,4611 octets source ;8264 décompressés.
Correspondance native VRAM8000 = sortie+1000. Légendes originales dans les
tuiles62..69 et72..79. Extension jusque6D/7D,96pixels x8 par choix. Les
pixels de CONTINUE sont repris tels quels ; seuls ceux de NEW GAME changent.
Police reconstruite depuis les petites lettres natives, couleur1 blanche et
ombre15 rouge sombre de la palette OBJ0. Aucun outil tiers requis.

Descripteur original85:888D : quatre records de7 octets +FF. Le nouveau a
six records +FF (43octets), avec positions X relatives-32,-16,0,16,32,48,
Y=-8 et tuiles3062..306C. Relocalisation dans des FF vérifiés de la banque85
avec réservation des textes source. Seuls les opérandes des LDA à2881F et
28824 sont modifiés ; banque85 et tous les opcodes conservés. Le moteur
natif produit six sprites OAM aux X96..176. Deux positions du curseur vérifiées.
Les pixels hors légende, logos, crédits, curseur et données de fin restent
identiques à la source. Une retouche du titre seul fonctionne sans traduction
des dialogues ni des lieux. Le nouveau jeu complète un essai d’ouverture de
10000 images ; aucun parcours intégral n’est certifié.
''';p.write_text(s,encoding='utf-8')
p=r/'etat_projet.json';d=json.loads(p.read_text(encoding='utf-8'));d.update(version='alpha 0.20',built_rom_sha256=sha(Path('work/treasure_hunter_fr_alpha20_candidate.sfc')),total_french_drafts=3494);d['menus'].update(extracted_entries=42,records=42,french_drafts=41);d['title']={'fields':2,'new_game':'NOUVEAU JEU','continue':'CONTINUE','capacity_pixels':96,'new_game_pixels':87,'continue_original_bitmap_preserved':True,'native_cursor_positions_verified':True};d['user_title_preferences']={'new_game':'NOUVEAU JEU','continue':'CONTINUE'};d['confirmation']={'fields':3,'native_choices_verified':True,'save_blocks_checked':True};p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for src,dst in [('alpha20_title_user_up/frame02400.png','apercu_titre_fr.png'),('alpha20_confirm_yes_final_sram/frame28500.png','apercu_confirmation_fr.png'),('alpha20_opening_final/frame03100.png','apercu_intro_fr.png')]:shutil.copyfile(Path('work/emulation')/src,r/dst)
print('Updated alpha20 documentation and preferred title wording')
