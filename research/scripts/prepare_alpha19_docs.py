from pathlib import Path
import json,hashlib,shutil
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
readme='''TREASURE HUNTER G — ATELIER FRANÇAIS — ALPHA 0.19
État du 6 décembre 2026. Le jeu n'est pas encore entièrement traduit.

DÉMARRAGE
1. Décompresser l'archive dans un dossier de travail.
2. Double-cliquer sur Lancer_editeur.cmd.
   Python 3.10+ avec tkinter est nécessaire ; aucune bibliothèque tierce.
3. Le projet_fr.json fourni s'ouvre automatiquement.
4. Choisir la ROM anglaise v1.0b2 ou son ZIP si elle n'est pas déjà détectée.
5. Retoucher le français, enregistrer le projet, puis exporter un patch IPS.

Le ZIP anglais fourni au départ est accepté directement. Aucune ROM n'est
incluse. Le patch vise la ROM ANGLAISE sans en-tête copieur, 4 194 304 octets :
  CRC32 : 41FF68C7
  SHA-256 : aa330a620d0091b82cccd22c2ac7580c8b78edae85a2f7076fafa918e697eb3b
Le japonais sert de référence éditoriale ; ce patch ne s'applique pas à la ROM JP.

CATÉGORIES ET BROUILLONS
3 489 champs ont un brouillon français, séparés dans l'éditeur :
- Dialogues : 2 774 répliques retenues, dont 136 dans Tutoriels.
  Ce catalogue n'est pas un script exhaustif certifié.
- Objets : 45 fiches ; équipements : 81 ; objets clés : 12.
  Nom, description et effet en combat séparés : 403 champs actifs.
- Bestiaire : 102 noms traduits parmi105 unités, avec rôles provisoires.
  Les trois emplacements réservés sont conservés sans traduction.
- Compétences : 80 champs, nom et description ; techniques, pièges et sorts.
  40 emplacements, dont six paires dupliquées.
- Menus : 32 messages natifs et quatre libellés graphiques de sauvegarde /
  chargement. Le message zéro reste intact pour analyse.
- Messages de combat : 66 textes séparés des noms du bestiaire.
- Lieux : 28 noms de sauvegarde, chacun sur deux lignes de huit caractères.
  Ils ne renomment pas les lieux cités dans les dialogues ni tous les autres
  écrans du jeu. Quatre cases vides de la table restent intactes.
Les 11 champs de remplissage d'inventaire restent également intacts.
Les compteurs de l'éditeur ne représentent pas un pourcentage du jeu complet.
Tous les textes français sont encore des brouillons à relire en contexte.

RETOUCHES
Le champ Français est inséré. Un champ vide conserve le texte source.
Le Nom complet du glossaire est séparé du libellé court en jeu et peut contenir
les accents, apostrophes et noms développés même lorsque le libellé est abrégé.
Conserver les marqueurs <ICON:53>, <F8:0C00>, etc. Ils représentent des icônes,
variables ou commandes du moteur, pas des caractères visibles.
Les retours à la ligne sont explicites. Répartir les lignes ajuste les dialogues
à leur cadre sans modifier leurs mots ; Ctrl+Z annule cette opération.
Le générateur refuse les largeurs excessives et les commandes incompatibles.
Les noms de combat sont limités à dix octets par une routine native du jeu.
États : todo = à faire ; draft = brouillon ; reviewed = relu.
Un statut reviewed ne certifie pas, à lui seul, un parcours complet du jeu.
Un changement externe du projet empêche son écrasement par une ancienne session.

POLICES DES SAUVEGARDES
Les dialogues utilisent la police principale, avec accents français et œ/Œ.
Les 28 lieux utilisent une petite police graphique distincte. Les32 lettres
accentuées et ligatures, le point, la virgule et le tiret y sont désormais ajoutés.
L'apostrophe doit être droite dans ce libellé. Deux lignes de huit caractères
maximum ; les accents occupent une case chacun. Le glossaire reste libre.
Les quatre titres/messages G000..G003 utilisent encore une troisième police :
lettres A–Z/a–z, espaces, ! et ? ; pas d'accents. Les limites propres à chaque
champ sont indiquées dans ses notes. La place après compression est contrôlée
à l'export ; une reformulation peut être nécessaire si la ressource déborde.
apercu_lieux_fr.png montre les tuiles des28 noms : c'est un aperçu calculé,
pas la preuve d'une visite naturelle de chacun des28 lieux.

CONSTRUIRE UN PATCH EN LIGNE DE COMMANDE
Depuis le dossier de l'atelier :
  python thg_project.py build "chemin/anglais.zip" projet_fr.json mon_patch.ips --rom-output "chemin/jeu_fr.sfc"
La source est vérifiée par son empreinte et reste intacte. Le checksum SNES de
la sortie est recalculé. Un rapport .build.json accompagne le patch.

METTRE À JOUR UNE EXTRACTION SANS PERDRE LES RETOUCHES
  python thg_project.py extract "chemin/anglais.zip" projet_fr.json --japanese "chemin/japonais.zip" --refresh
Les textes français, notes, statuts et noms complets sont conservés. Une entrée
traduite qui ne peut plus être rattachée reste dans orphaned_entries et bloque
l'export jusqu'à réconciliation ; elle n'est jamais supprimée silencieusement.

VALIDATIONS ET LIMITES DE CETTE VERSION
- Reconstruction sans retouches identique octet pour octet ; application IPS
  indépendante, checksum et zones modifiées vérifiés.
- Contrôles de l'éditeur : catégories, filtres, limites, sauvegarde et protection
  contre les sessions périmées ; essais tkinter sans commande du bureau Windows.
- Écrans natifs de sauvegarde et de chargement : titres français, Sauvegarde,
  Vide et Grotte d'Iraato observés. Tuiles et petite police vérifiées en VRAM.
- Les32 accents et trois signes ajoutés ont été vus dans des essais de police
  remplaçant seulement le premier nom de lieu. Ce ne sont pas des visites des
  zones d'origine. Les autres noms doivent encore être revus dans leurs zones.
- B069 reprend le nom variable du héros : commandes validées, lecteur de nom
  testé avec des noms modifiés. Le combat naturel correspondant reste à tester.
- Trois fausses répliques issues de données compressées ont été exclues avec
  preuve de décompression native ; aucune traduction française n'a été perdue.
- L'ouverture est contrôlée sur10 000 images. L'extraction complète, les autres
  textes graphiques, les menus restants, la cohérence éditoriale en contexte,
  les échanges, tous les combats et un parcours intégral restent à terminer.

FICHIERS PRINCIPAUX
Lancer_editeur.cmd / thg_editor.py : interface de retouche.
projet_fr.json : travail éditorial à sauvegarder régulièrement.
thg_project.py / thg_codec.py / thg_tool.py : construction et extraction.
thg_graphics.py / thg_places.py / thg_lz.py : ressources graphiques éditables.
treasure_hunter_fr_alpha19.ips : patch de cette version de travail.
verification_*.json : résultats et limites des contrôles ciblés.
'''
(r/'LIRE_MOI.txt').write_text(readme,encoding='utf-8')
p=r/'notes_techniques.txt';text=p.read_text(encoding='utf-8').replace('NOTES TECHNIQUES ALPHA 0.18','NOTES TECHNIQUES ALPHA 0.19',1).replace('Le catalogue courant retient 2 759 candidats','Le catalogue courant retient 2 774 candidats');text+='''
ALPHA19 — SAUVEGARDE ET CHARGEMENT
G000..G003 : ressource LZ PC25EC28,1490 octets, sortie7314.
Les rangées hautes et basses des glyphes doivent être modifiées ensemble.
G000=chargement, G001=sauvegarde, G002=statut, G003=emplacement vide.
Police limitée à A–Z/a–z, espace, ! et ? ; aucune commande VWF.

P000..P027 : table de lieux de sauvegarde, indépendante du script.
Source PC16363E, pointeur PC160012 (tableAC8000 index9),449 octets.
Sortie EN1025 octets :32 slots de16 mots,8 colonnes x2 lignes ;28 actifs.
JP même pointeur,615 octets compressés /1024 décompressés. Les glyphes
japonais ont été relus dans leur ressource graphique, avec mots source
conservés dans jp_raw_hex. 魔人の塔 est aussi attesté dans le script2472D7.
Les noms du script2472A7.. ne sont pas la source de l'écran de sauvegarde.
La ressource française est relocalisée dans des FF vérifiés de la banqueAC,
avec le même allocateur que les noms de combat pour éviter les chevauchements.

Petite police : PC162FD9, pointeur160010 (index8),634 octets source ;
sortie8276. Les glyphes originaux sont préservés, ainsi que les84 octets de
fin. Tuiles95..B4 libres utilisées pour32 accents/ligatures, B5/B6/B7 pour
point/virgule/tiret ; couleur3 et palette natives. La police est recompressée
et relocalisée en banqueAC. Les ressources compressées originales restent
intactes. La nouvelle copie VRAM des35 glyphes est contrôlée.

Compression native :00 fin ;01..7F littéraux (longueur exacte) ;80..FF copie
longueur=(cmd&7F)+3, distance=octet_suivant+1. Chevauchement autorisé.
Encodeur à coût minimal incluant les paquets littéraux ; round-trip vérifié.
Les trois faux dialogues2F828E/2F858C/2F8C9E appartiennent aux ressources
DF8020 etDF89BE, reproduites à l'octet depuis leurs sorties natives.
Voir rejected_roots dans dialog_source_roots.json pour la provenance.
Les validations de ressources ne certifient pas un parcours intégral du jeu.
''';p.write_text(text,encoding='utf-8')
p=r/'etat_projet.json';d=json.loads(p.read_text(encoding='utf-8'));d.update(version='alpha 0.19',date_client='2026-12-06',built_rom_sha256=sha(Path('work/treasure_hunter_fr_alpha19_candidate.sfc')),dialog_candidates=2774,total_french_drafts=3489,unextracted_categories=[]);d['battle_names'].update(french_drafts=102,unresolved_dynamic_entry=None,dynamic_alias_restored='B069.name',natural_dynamic_encounter_verified=False);d['menus'].update(extracted_entries=37,records=37,french_drafts=36,graphic_labels_translated=True,graphic_labels_complete=False);d['places']={'records':28,'french_drafts':28,'scope':'Save/load location labels only; not all location-text paths.','native_observed':[0],'all_original_zones_verified':False};d['small_save_font']={'new_accented_letters':32,'new_punctuation':3,'native_vram_verified':True};d['false_dialog_roots_removed']=['2F828E','2F858C','2F8C9E'];d['remaining_work']=['Prove complete extraction across all text engines','Translate remaining graphics and text paths','Review French terminology, story fidelity and layouts in original contexts','Verify original zones, exchanges, all menus and battles, and a full game playthrough'];p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for src,dst in [('alpha19_save_final/frame30000.png','apercu_sauvegarde_fr.png'),('alpha19_loading_font_final/frame02400.png','apercu_chargement_fr.png'),('alpha19_opening_font_final/frame03100.png','apercu_intro_fr.png')]:
 path=Path('work/emulation')/src
 if path.exists():shutil.copyfile(path,r/dst)
print('Updated alpha19 documentation and state')
