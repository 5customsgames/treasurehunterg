# Reprise du projet Treasure Hunter G FR

## Validation Mesen Alpha45 — 20 décembre 2026

MesenCE 2.2.1 Linux x64 AOT a été installé dans l'environnement de test depuis l'artefact officiel de build (workflow 49987792766, commit MesenCE `8c7f540a20797682c9937d44a05301fb6357166e`, artefact 17085514585). Exécutable : SHA-256 `c71458de1cfc3bb30954979a7838349ecfaf6271bb7311c667e87282e07c915a`.

Le TestRunner headless charge la ROM EN exacte (SHA-1 `BF23C193159C89DFEE1CABC6C1B81CC3289E6805`), reconnaît Treasure Hunter G / SNES / NTSC / LoROM / FastROM et exécute 1800 frames avec le contrôleur SNES Port 1 ; code de sortie 0. Le même contrôle visuel à la frame 1800 a aussi chargé la ROM japonaise et la candidate Alpha43. L'écran d'ouverture Alpha43 affiche bien le texte en français ; l'EN source affiche l'anglais et la JP originale le japonais. C'est un smoke test du prologue, pas une validation complète du jeu.

Trace des quatre racines Alpha45 pendant ce démarrage :
- D2DB3C7 : 13 lectures à DB:B3C6–DB:B3D2, frame 390, PC observé 80:AE66 (avec quelques transitions 80:AE50/80:AE8C). Le pointeur source du lecteur générique est DP `$3E = DB:B3C4`, Y commence à 2. Octets lus : `0F003F81F71B06003E30EEE0FE`.
- D061AB6, D1A53BA et D1B538C : aucune lecture pendant ces 1800 frames.
- Attention : 80:AE66 est un lecteur générique de données ROM, pas une routine exclusivement dédiée aux dialogues. Le fait que D2DB3C7 soit lu ne prouve donc pas à lui seul que le texte apparaît à l'écran. De plus, ses octets sont identiques dans les ROM EN et JP et le décodage reste partiel : le garder en `todo`, sans traduction ni promotion.
- Les anciens points d'accroche 84:E3B8 et 84:E30D n'ont pas été exécutés (0 hit). Ne plus les considérer comme des points d'entrée validés. Le script de trace a été remplacé par une observation du lecteur générique et des lectures candidates.

Script reproductible : `research/scripts/mesen_alpha45_runtime_probe.lua` (headless) ; trace interactive Mesen : `research/scripts/trace_event_dialogue_banks.lua`. Rapport : `research/reports/verification_alpha45_event_pointer_chain.json`. Aucun savestate utilisateur n'était disponible ; les événements hors séquence d'ouverture ne sont pas encore validés.



## Mise à jour Alpha44 — audit des ROM sources, 19 décembre 2026

Les deux archives fournies par l'utilisateur ont été extraites et vérifiées. ROM anglaise traduite : 4 194 304 octets, SHA-256 `aa330a620d0091b82cccd22c2ac7580c8b78edae85a2f7076fafa918e697eb3b`. ROM japonaise originale : 3 145 728 octets, SHA-256 `683f5755fdce9c073561d5907f9182884eb203d4e52f84488440dd8dd8223005`. Les deux empreintes correspondent exactement aux constantes du codec.

Le scan 0F/alignement japonais a été reproduit. Les 145 candidats non indexés restant après Alpha43 ont tous les mêmes octets bruts aux mêmes offsets dans les deux ROMs ; les lectures anglaises sont des fragments/données ou des faux positifs. Aucun n'est promu. Les 20 candidats FE en attente sont classés : deux fragments imbriqués dans des racines parentes, les autres des séquences de contrôle, données ou décodages illisibles. Un scan complémentaire des marqueurs 0F présents uniquement dans la ROM anglaise a trouvé 13 fragments de quatre octets, sans dialogue autonome.

Aucune ROM Alpha44 n'est créée : Alpha43 reste la dernière version compilée. La prochaine passe doit s'appuyer sur l'analyse des pointeurs et des scripts événementiels, avec traces Mesen, plutôt que sur l'import automatique des candidats 0F.


## Mise à jour Alpha43 — 19 décembre 2026

La branche de travail actuelle est `alpha43-fe-followups`. L'utilisateur a confirmé en jeu les trois textes Alpha42 (D18FCB2, D0A1D20 et D0AC054).

Le candidat ROM Alpha43 ajoute 15 racines de dialogue 0F/FE non indexées et resegmente 14 répliques parentes pour éviter les phrases françaises complètes suivies d'un fragment redondant. Le projet retouchable passe à 2 908 entrées ; le manifeste des racines passe à 2 876 offsets. Les nouvelles traductions restent en brouillon jusqu'à vérification en contexte.

ROM candidate Alpha43 : SHA-256 `4b5554e5d5959c3a1de03811c3b7ee2ce6a8abcceca8f1ad0f92009fa94f5015`, somme SNES `BF33`. Delta Alpha42 → Alpha43 : 1 644 octets, SHA-256 `031c660861676414e691f4c9180c0d76e9b293a5e07124382b1a154247cbf468`. IPS complets composés : US `7554c45ee706f8fb9e071f7d011d2e6f8c0a95a8a4bc3b2fbceaef7f55dc5554`, JP `a3e42bb25a4d0b415710685ca434efdf355ed0948a4e0f8b8515a9781516b080`.

Limites : les ROM sources originales US/JP n'étaient pas présentes lors de la composition Alpha43 ; les IPS complets avaient été composés à partir des patches Alpha42 et du delta, sans nouvelle application depuis les ROM sources. **Mise à jour du 20 décembre :** Alpha43 a depuis été chargé dans MesenCE 2.2.1 ; le prologue d'ouverture s'affiche en français à la frame 1800. Cela valide ce contrôle visuel précis, pas l'ensemble des dialogues ni les déclencheurs. Quinze racines lisibles ont des signatures et terminateurs vérifiés dans Alpha42, mais leur déclenchement réel et leur alignement japonais restent à confirmer. Vingt autres candidats FE restent en attente.

Ne pas présenter Alpha43 comme une traduction complète ou validée en jeu. Le prologue est maintenant contrôlé dans Mesen ; la prochaine vérification utile est une trace avec une sauvegarde placée avant l'événement ou le PNJ concerné, puis une passe sur les vingt candidats FE restants.

État du 15 décembre 2026. **Lire ce guide, puis REPRISE_LLM.md avant toute action.**

## Objectif et état réel

Traduire tout Treasure Hunter G en français et fournir un éditeur exploitable avec
catégories distinctes. Cet objectif n’est PAS atteint. Anglais : base technique ;
japonais : vérification du sens. Conserver CONTINUE, NOUVEAU JEU et leur police
harmonisée, les crédits « Traduction Française » / « 5CUSTOMS » dans la petite
police originale. Aucun logo.

## Livraison actuelle : alpha32

`outputs/treasure_hunter_fr/Atelier_Treasure_Hunter_FR_alpha32.zip` :
1 301 078 octets ; 69 fichiers de contenu + manifeste. Le ZIP extrait reconstruit
exactement IPS et ROM. SHA256 ROM :
`d1178b6859434b3f468b8f0210ab96ca52dab75837a5a61b251b6173fe6adf33`.
Le manifeste et les sources internes du ZIP restent figés sur cette livraison ;
alpha31 (`8b50ac64…`), alpha30 (`8b90491c…`) et les archives antérieures sont
conservées figées. Empaqueteur : `research/scripts/package_alpha32.py`,
explicitement versionné, à ne jamais relancer.
Catalogue : 2804 candidats de dialogues, 786 autres champs, 3575 brouillons FR ;
Menus : 80 champs dont 79 brouillons ; Messages de combat : 69 champs ;
HUD / panneau de statut : 10 libellés.
Ces nombres ne prouvent ni exhaustivité, ni relecture, ni validation en contexte.

## Intégration alpha30 achevée : commandes de combat

Dans Menus, trois nouveaux champs indépendants :
- U020.message : ALLIES → ALLIÉS, japonais なかま ; 20px sur24.
- U021.message : STATS → EXAMINER, japonais しらべる ; 30px sur32.
- U022.message : END TURN → FIN TOUR, japonais おわり ; 29px sur32.

Sources : `thg_interface.py`, extraction `thg_project.py`, `projet_fr.json`.
Les sources japonaises sont reconstruites depuis les références de CARTE avec
leurs véritables indices de police ; ne jamais aligner simplement les indices EN/JP.
Voir `research/reports/battle_commands_template_audit30.json` et
`research/evidence/battle_commands_jp_actual30.png`.

Ressources PC2F89BE / PC2F9BB2 : 4096/4080 octets décodés, 2098/1547 compressés,
capacités2656/1585. ALLIÉS C3/C4/C5 (carte0244), EXAMINER0C/C7/C8/09 (02C4),
FIN TOUR C9/CA/CB/CC (0344), ligne basse +0040. Paires09/19 et0C/1C vides et
sans référence statique dans la source : gardes obligatoires. **C6/D6 et mot22C6
à0FB6 restent intacts**, usage partagé ambigu. Aucun de ces glyphes n’est dans
le pool emprunté de l’inventaire. Les variantes d’inventaire sont régénérées depuis
la police normale : ne pas livrer l’ancien prototype qui ne modifiait que celle-ci.
`COMPACT_IDS` inclut les commandes ; `config_stream` doit filtrer seulement
`CONFIG_IDS|CUSTOM_IDS`, sinon une commande seule crée un flux de réglages parasite.

## Intégration alpha31 : HUD / panneau de statut

Catégorie intégrée à la livraison alpha31. La référence compilée est `8b50ac64…` ;
vider les dix champs HUD reconstruit alpha30 `8b90491c…` à l'octet près
(garde de régression ci-dessous). Le projet compte 2804 répliques, 786 autres
champs et 3575 brouillons français.

- Dix libellés éditables dans « HUD / panneau de statut » : H000..H009 →
  NIV, PV, SP, ATTAQUE, VITESSE, GARDE AV, CRITIQUE, GARDE AR, ESQUIVE, FAIBLE.
  Deux-points retirés en alpha32 ; le candidat alpha33 les rétablit sur
  ATTAQUE:, GARDE AV: et GARDE AR: (voir la section alpha33 ci-dessous) ;
  ACT et EXP restent inchangés (déjà corrects).
- Sémantique validée sur le japonais (`work/apply_hud_semantics.py`, trace
  conservé) : H002 garde **SP** (ressource propre du jeu, japonais HUD « SP »,
  potion SP ; pas « PM ») ; H009 **FAIBLE** pour 弱点 (21 px sur 24, remplace
  ELEM) ; Fガード/Bガード → **GARDE AV / GARDE AR** harmonisés dans le HUD,
  les tutoriels (D02FC69, D02FCBE, D0A2E8B), le tutoriel de contrôles
  (D0A4185, D0A41C0) et les deux graines de garde (I095/I099 description et
  battle_use). Glossaire : `outputs/treasure_hunter_fr/GLOSSAIRE.md`.
- Ressources : page0 `DF8020` (tuiles de carte `0x100..0x1FF`) et modèle
  `DF9BB2`, lignes31..36. SP utilise la tuile `0x13B` ; FAIBLE utilise les
  tuiles libres `0x19E/0x19F/0x1B0`. La tuile deux-points `0x148` et les
  chiffres `0x50..0x59` restent intacts ; mots de carte avec le bit `0x2000`.
  La page1 `DF89BE` n'est pas touchée, donc la copie de police d'inventaire en
  banque3F reste identique.
- **Bug corrigé le 14 décembre** : le build `work/hud_sp_faible.sfc`
  (`17aec60a…`) ne peignait pas SP — la condition « texte français identique à
  l'anglais » de `thg_hud_status.apply()` sautait H002 (SP == SP), laissant la
  cellule de carte anglaise `0x217F` au lieu de `0x213B`. Corrigé : un libellé
  est peint dès qu'il a un texte français, même identique à l'anglais. Le
  candidat corrigé `work/hud_sp_faible_r2.sfc` (SHA256
  `8b50ac64955ad2e47e05d5965381ce7aa8a43ddb5537829c5d10557d280a8078`) ne
  diffère du build fautif que par la cellule SP (1 octet de ressource carte +
  la tuile glyphe `0x13B`) ; il est identique à hud31 pour cette tuile.
- Démontré sur le candidat corrigé `8b50ac64…` : exécution native
  `work/emulation/hud_sp_faible_r2_53500_dump` (script hud31_53500 éprouvé,
  état52340, dump frame53500), sortie 0, frame 53820, SHA ROM confirmé.
  Vérification `verify_hud_semantics32.py` : 31/31 tuiles de glyphes identiques
  octet pour octet, **0 échec** mot de carte / cellule de valeur / cellule
  deux-points. La ROM ne diffère de `reprise_alpha30.sfc` que par `DF8020`,
  `DF9BB2` et la somme de contrôle ; `DF89BE` et la banque3F inchangées.
  Rapport : `research/reports/hud_labels_semantics32.json` (+2 PNG), copié dans
  le ZIP alpha31 sous `verification_panneau_statut31.json`, aperçu sous
  `apercu_panneau_statut_fr.png`.
- Démontré dans l'éditeur (test Tk headless `smoke_hud_editor31.py`) : la
  catégorie liste les dix champs, ATTAQUE 28/32 px, SP 8/8, FAIBLE 21/24
  (32/32 px pour ATTAQUE:/GARDE AV:/GARDE AR: dans le candidat alpha33).
- Garde de régression démontrée : restaurer les neuf chaînes françaises
  pré-correction (D02FC69, D02FCBE, D0A2E8B, D0A4185, D0A41C0, I095/I099
  description+battle_use) et vider les dix champs HUD reconstruit exactement le
  binaire alpha30 `8b90491ccaca11c3a1caf90f3526faa8bd559c959a4d446237edcedcb3703eb1` ;
  aucune retouche française antérieure n'a bougé.
- Supposé : réutiliser des tuiles vides et non référencées de la page0 est sûr
  hors du panneau ; le biseau 1px approxime le style manuel d'origine ; la
  tuile `0x13B` libre convient à SP comme elle convenait à PM.
- Non testé : autres contextes du panneau (valeurs longues, variantes d'icônes
  élémentaires), interaction manuelle complète de l'éditeur (clic, édition,
  sauvegarde) au-delà du test Tk headless, CRT/matériel réel. Les runs
  intermédiaires `hud_sp_faible_53500` (sans dump) et `hud_sp_faible_53500_dump`
  (build fautif `17aec60a…`) ne sont pas des preuves du candidat corrigé ; le
  candidat historique hud31 `a01e34e2…` (PM/ELEM) non plus. Ne pas présenter
  un prototype comme un test du binaire alpha30.
- Preuves : `research/reports/hud_labels_semantics32.json`,
  `hud_labels_semantics32_native.png`, `hud_labels_semantics32_closeup.png`,
  `research/scripts/verify_hud_semantics32.py`,
  `research/scripts/check_hud_alpha30_regression.py`,
  `research/scripts/smoke_hud_editor31.py` ; module `thg_hud_status.py`.
  Historique : `hud_labels_editor31.json`, `verify_hud_editor31.py`.

## Intégration alpha32 : barre d'action du bas (« PV »)

Livraison sans nouveau champ éditeur : repassage par tuiles natives de la
barre d'action du bas (ressource DF9BB2 lignes 2-3, runtime rows 23-24), où
« HP » restait anglais. Module `thg_bottom_bar.py` et drapeau projet
`bottom_bar_pv` (projet_fr.json) ; drapeau absent ou faux = construction
inchangée à l'octet près. Méthode : copies de tuiles en banque0 uniquement —
t040 (0x140) := P (copie de t041), t041 (0x141) := V (copie de 0x1D6, glyphe
V natif non référencé) ; tilemap intacte ; la police PATTERNS du panneau ne
sert pas à cette barre. Deux-points partagé 0x148, chiffres 0x50..0x59,
anneaux moteur 0x14D..0x14F et nom scratch 0x60..0x69 intacts ; « ACT »
inchangé.

- Références : reconstruction canonique `d1178b68…` (pipeline, checksum
  recalculé `0A53`) ; candidat prouvé nativement `c8a52327…`. Corps
  identiques hormis les 4 octets `0x7fdc..0x7fdf` (champ checksum SNES
  obsolète dans le candidat : `0C65` hérité d'alpha31) ; la preuve native
  est transposable (Mesen ignore ce champ).
- Démontré sur le candidat (prototype
  `research/scripts/prototype_bottom_bar_pv32.py`, run
  `work/emulation/bottom_bar_pv32_53500_dump`, complet 53820, exit 0) :
  barre d'exploration frame 53500 « PV 62/62 » / « ACT 8/8 » ; barre de
  portraits frame 52900 « PV 99 » / « PV 62 » ; panneau de statut français
  intact ; CHR runtime 0x140/0x141 == P/V non écrasé par le moteur.
  Aperçu : `apercu_barre_actions_pv.png`.
- Démontré nativement sur le canonique `d1178b68…` : barre du bas en
  bataille — runs `bottom_bar_pv32_battle_alpha32` + contrôle alpha29
  `d2f50ab8…`, frames 52630-53030 « PV 99 »/« PV 62 » contre « HP 99 »/
  « HP 62 » au contrôle (frame 52900 bit-identique entre l'ancien run
  alpha29 et le nouveau contrôle) ; preuve
  `research/evidence/battle_bar_pv_vs_hp_52900.png`, rapport
  `research/reports/verification_barre_bataille32.json`.
- Matrice de régression démontrée à l'octet près : drapeau actif + champs
  HUD remplis = `d1178b68…` (alpha32) ; drapeau absent ou faux + champs HUD
  présents = alpha31 `8b50ac64…` ; drapeau absent ou faux + champs HUD
  vidés = alpha30 `8b90491c…`.
- Audit r6 : `research/reports/labels_hors_panneau_audit32.json` (le ZIP
  alpha32 figé contient la version r4 sous
  `verification_barre_actions32.json`).
- Preuves et sources : `thg_bottom_bar.py`, `package_alpha32.py`,
  `verification_paquet_alpha32.json`, `verification_portee_alpha32.json`.

## Candidat alpha33 : deux-points HUD (non empaqueté)

Le projet courant rétablit les deux-points après ATTAQUE, GARDE AV et GARDE AR
(H003/H005/H007), comme le panneau anglais. Les libellés restent dans leurs
quatre tuiles : un deux-points de deux pixels avec ombre basse est peint dans
les deux derniers pixels de la dernière tuile ; GARDE AV:/GARDE AR: resserrent
l’espace entre les mots de 3 à 2 px pour tenir en 32 px. Carte, page1, chiffres
et valeurs inchangés. Alpha32 reste figée : aucun ZIP/IPS/manifeste alpha33
n’a été créé.

- Build pipeline : `3c09c0ecdd485e0a8469ff84c9b9635ea37680945270285020cf6b18ea63a7ee`
  (`work/hud_colons33_candidate.sfc`), 3575 champs insérés, f0 1851/2462.
  Diff vs alpha32 : cinq tuiles page0 (0x14A,0x16A,0x16B,0x17E,0x17F), le flux
  f0 recompressé et le checksum ; carte et page1 identiques.
- Preuve native : `work/emulation/hud_colons33_53500_dump` (script hud31_53500,
  état 52340, frame 53500), exit 0, 53820 frames ; 31/31 tuiles, 0 échec ;
  valeurs/icônes identiques au run alpha31 `hud_sp_faible_r2_53500_dump` ;
  rapport `research/reports/hud_colons33.json`, images `hud_colons33_native.png`
  et `hud_colons33_closeup.png`, script `verify_hud_colons33.py`.
- Garde : remettre ATTAQUE/GARDE AV/GARDE AR sans deux-points et reconstruire
  reproduit alpha32 `d1178b68…` à l’octet près.
- Éditeur : un deux-points final est accepté pour le HUD ; les trois champs
  affichent 32/32 px. La suite Tk complète n’a pas été relancée pour ce candidat.
- Non testé : autres membres, valeurs à trois chiffres, CRT/matériel réel,
  parcours complet avec le candidat.

## Audit boutique r7 (ROM/script, non natif)

La boutique n'a toujours pas de savestate ni de route de capture. L'audit r7
reste donc au niveau ROM/script et remplace la ligne « boutique non auditée » :

- Huit chaînes anglaises identifiées et absentes de `projet_fr.json`, identiques
  à l'octet près dans l'EN, alpha32 et le candidat alpha33 : `09D70A` (stock),
  `09D7C3` (lot), `09D807`/`09D819` (destinataire), `09D9F6` (total), `09E076`
  (suite du prêtre), `09E0FC` (don de 50 Giv), `01514B` (vente).
- Les sept racines FE sont précédées de `0F` mais hors du manifeste curé
  `dialog_source_roots.json` ; `01514B` est une chaîne inline de 17 octets sans
  racine `0F` ni pointeur absolu retrouvé.
- Le builder existant sait relocaliser une racine FE (saut + remplissage, octet
  FE et octets suivants préservés) : aucune nouvelle mécanique n'est nécessaire
  pour les sept racines. `01514B` demanderait un writer ciblé ≤17 octets
  (« Qui vend ? » = 9 octets) ou l'analyse de son consommateur.
- `D09E046` est traduit, mais le script EN enchaîne sur `09E076` « do for you? » ;
  si ce fragment s'affiche, la fenêtre du prêtre mélangera les langues.
- Police 8 px de la liste d'articles, des prix et du Giv : source non identifiée.
- Preuves : `research/reports/boutique_prompts33.json` (0 échec) et
  `research/scripts/audit_shop_prompts33.py` ; vue d'ensemble r7 dans
  `labels_hors_panneau_audit32.json`.

## Implémentation boutique r7 (candidat shop33)

Les cinq racines FE propres de la boutique sont traduites et construites, en
réutilisant le mécanisme de relocalisation existant (aucune mécanique
nouvelle). Décalages décimaux, textes et largeurs validées par
`validate_translation` (comptage conservateur) :

- `D09D70A` (644874, stock) : « Vous n'avez pas \<F8:1678\> ? / Vous en
  trouverez ici ! » — 213/145 px, 2 lignes ;
- `D09D7C3` (645059, prix total) : « Ce sera \<F8:04035E0170\> Giv pour /
  l'ensemble. D'accord ? » — 163/130 px, 2 lignes ;
- `D09D807` (645127) et `D09D819` (645145, destinataire) : « Qui reçoit
  \<F8:18\> ? » — 179 px, 1 ligne ;
- `D09D9F6` (645622, total reçu) : « Total : \<F8:04035E0170\> Giv. D'accord ? »
  — 195 px, 1 ligne.

Démontré :

- cinq nouvelles lignes dans `projet_fr.json` après `extract --refresh`
  (2809 dialogues, 3580 champs traduits contre 3575) ; `D09E076` correctement
  absent ; manifeste `dialog_source_roots.json` étendu de manière
  additions-only (5 décalages décimaux triés + 5 entrées `fe_evidence`,
  2774 → 2779) ;
- vérification structurelle des cinq racines réussie : saut `F8 06` + adresse
  CPU LE 3 octets conforme à `pc_to_cpu(segment)`, remplissage `0x11`,
  terminateur FE préservé, texte relocalisé redécodé à l'identique (+ commande
  de retour ajoutée), cédille → `0xBE` (mappage établi, déjà utilisé dans 105
  brouillons) ;
- diff octet à octet contre `hud_colons33_candidate.sfc` entièrement classifié,
  0 plage inexpliquée sur 8334 : 20 plages de racines boutique, 1 checksum
  (`0x7FDC`, écrit par le builder, lignes 749-752 de `thg_project.py`), 5825
  plages d'allocation (≥ `0x360000`, décalage de réallocation), 2488 plages
  d'adresses de sauts réadressées (opcode `F8 06` inchangé), 0 plage du flux
  d'interface (la barre du bas PV est identique à la base) ;
- delta d'avertissements exactement +10 contre le candidat `hud_colons33`
  (2 par nouvelle racine : « racine non observée en émulateur » + « traduction
  non marquée relue »), 0 supprimé ; 6344 avertissements au total.

Candidat : `work/shop33_candidate.sfc` SHA256
`d3d364f9b3fb2fc61cac15438132e696de05742aaf567fe523ed73c23f8a3926` (somme de
contrôle `8CA5`), construit sur `hud_colons33_candidate.sfc`
(`3c09c0ec…`) ; ROM/IPS jamais committés ; rapport curé
`research/reports/shop33_candidate.json`.

Incident et avertissement : le premier build (`7b9bc303…`, somme `8CEA`) avait
été produit avec `bottom_bar_pv=False` — `extract --refresh` retire
silencieusement ce drapeau de `projet_fr.json` alors que HEAD le portait.
Drapeau restauré en dernière clé de premier niveau (écriture exacte Formule A :
`crlf(json.dumps(d, indent=2, ensure_ascii=False))`, sans saut de ligne final ;
round-trip vérifié, +26 octets), puis reconstruction. Contre-preuve : build
invalide vs build final = exactement 2 checksums + 31 plages du flux
d'interface ; build final vs `hud_colons33` = 0 plage de flux. **Après chaque
`extract --refresh`, réajouter `bottom_bar_pv: true` (dernière clé, Formule A)
avant de construire**, sinon la barre du bas régresse vers HP au lieu de PV.

Frères différés (non traduits, non construits) :

- `09E076` : suite du prêtre — le français `D09E046` se termine déjà par la
  question complète « Que désirez-vous ? » ; l'anglais EN scinde la question
  entre `D09E046`+`09E076`, le japonais a une seule racine `D09E046` contenant
  la question entière. Un français vide passerait `validate_translation` et le
  chemin court est structurellement possible, mais la chaîne de sauts n'est pas
  testée : différé pour éviter un risque non prouvé ;
- `09E0FC` : le `<BYTE:0F>` interne rend `decoded['opaque']` non vide et
  `candidates()` ignore inconditionnellement les racines opaques ; exige un
  changement de logique d'extraction ou une analyse au niveau octet du préfixe
  `9a 0f` (même position en japonais) ;
- `01514B` : chaîne inline terminée FF sans racine `0F`, sans pointeur ni
  consommateur localisé, sans chemin de build ; exige un writer en place ≤17
  octets ou l'analyse de son consommateur ; traitement non tranché.

Non testé : aucune exécution native en boutique, auberge ou porte ; la preuve
native de ces fenêtres reste en attente d'une route de capture (la preuve
native via le consommateur first_dialog concerne les vingt-huit prompts non
observés, voir la section Implémentation des 28 prompts ; pas les racines
boutique). La police 8 px de la liste d'articles/prix/Giv reste non identifiée.

## Audit des fenêtres non observées (ROM/script, non natif)

Même méthode que l'audit boutique, étendue aux autres fenêtres sans capture
native : vingt-huit prompts anglais visibles identifiés, tous terminés FE, tous
absents de `projet_fr.json` et identiques à l'octet près dans l'EN, alpha32 et
le candidat alpha33 :

- six prompts d'auberge (`09BE60`, `09BEC1`, `09BF5B`, `09BFBB`, `09BFF8`,
  `09C010`) : accueil/prix Sebia, Akrass, Ravi et confirmation ;
- dix-huit prompts de transaction : vente d'objets (`01793E`), grenouilles
  (`0A2641`, `0A2675`, `0A74C5`, `0A74EE`, `19177E`, `191AA4`), extraits et
  remèdes (`0A6DD2`, `0A6F59`), Galgaga (`0B9C54`, `0B9C6D`), acheteurs de la
  région 191 (`191492`, `191552`, `19167D`, `1916C0`, `191831`, `191933`,
  `191B2D`) ;
- deux prompts de porte (`1933E7` Hi-potion, `193535`) ;
- deux prompts de quête/accompagnement (`09D5A6`, `09ECDF`).

Limites démontrées :

- un scan brut de toutes les chaînes FE précédées de `0F` rend des milliers de
  candidats, la plupart du code ou des fragments : la liste est curée, pas
  exhaustive ;
- recherche d'adresses CPU 3 octets (petit puis grand endian, `pc_to_cpu`) dans
  toute la ROM : aucun candidat pour 26 des 28 racines ; deux candidats de
  séquence d'octets BE (`0A2675` → `25BFDC`, `09ECDF` → `2D94C7`), non vérifiés
  et probablement faux positifs. Le moteur atteint donc ces racines par un
  autre mécanisme (référence relative ou calcul à l'exécution) : non testé ;
- sens japonais vérifié au même décalage dans `jp.sfc` ; aucune capture native
  des scènes réelles d'auberge, de vente ou de porte n'existe (la preuve
  native des racines via le consommateur first_dialog est venue après coup,
  voir la section Implémentation des 28 prompts).

Preuves : `research/reports/unobserved_prompts33.json` (0 échec) et
`research/scripts/audit_unobserved_prompts33.py`.

## Implémentation des 28 prompts non observés (candidat prompts33)

Les vingt-huit racines FE curées de l'audit (six auberges, dix-huit
transactions, deux portes, deux quêtes) sont traduites et construites, en
réutilisant le mécanisme de relocalisation existant (aucune mécanique
nouvelle). Brouillons français finaux passés par `validate_translation`
(ordre des jetons identique à l'EN, pas de `F8:06`/`F8:08`, pas de FF/FE
encodés, largeurs 216/224 px, nombre de lignes ≤ min(4, lignes EN)) : 0
échec. Registres : vouvoiement aux auberges, marchands, gardes et quêtes ;
tutoiement de Galgaga (`0B9C54`/`0B9C6D`, prolongation de `D0B9C43` déjà
traduite) ; registre juvénile pour la chèvre de `09ECDF`. Cas particuliers :
`09BE60` (Sebia) — « OK? » anglais omis, la limite de 2 lignes interdit
« D'accord ? » sans dépasser 224 px ; `0B9C6D` — « Potion extrême » selon le
glossaire ; `191B2D` — « Dr Hello » sans point, « Seulement » omis pour la
largeur. La devise « Giv » et les jetons d'icônes/valeurs sont conservés
exactement ; les espaces de garniture finaux anglais sont supprimés.

Démontré :

- manifeste `dialog_source_roots.json` étendu de manière additions-only :
  2779 → 2807 décalages décimaux (triés, uniques) et 8 → 36 entrées
  `fe_evidence` ; format CRLF/ASCII/sans saut de ligne final préservé
  (57 insertions + 1 suppression de virgule) ;
- `extract --refresh` produit 2837 dialogues ; les 28 nouvelles lignes sont
  présentes avec `japanese`/`jp_raw_hex` et
  `jp_alignment="same_offset_candidate"` ; `bottom_bar_pv` réajouté en
  dernière clé (Formule A) avant construction, confirmé par build.json ;
- candidat `work/prompts33.sfc` SHA256
  `58df73df924351ad8756ad20fadc1fd00f0bdbc57b6b2f32f97c358dfe8b00e6` (somme
  `E1D3`, 3608 champs traduits contre 3580, 6400 avertissements), construit
  sur `shop33_candidate.sfc` (`d3d364f9…`) ; ROM/IPS jamais committés ;
  rapport curé `research/reports/prompts33_candidate.json` ;
- vérification structurelle des 28 racines réussie : saut `F8 06` + adresse
  CPU LE 3 octets conforme à `pc_to_cpu(segment)`, remplissage `0x11` et
  terminateur FE préservés, texte français relocalisé redécodé à l'identique
  après mappage des codes d'accent (`<BYTE:xx>` → glyphes 0xB0..0xCF) et
  troncature au premier jeton de chaîne `<F8:06…>` ;
- diff octet à octet contre le candidat shop33 entièrement classifié, 0 plage
  inexpliquée sur 9211 : 169 fragments de racines (les 28 spans couverts, 1 à
  11 plages chacun), 1 checksum (`0x7FDC`), 6368 plages d'allocation
  (≥ `0x360000`), 2673 plages d'adresses de sauts réadressées, 0 plage du
  flux d'interface ;
- delta d'avertissements exactement +56 (2 par nouvelle racine), 0 supprimé ;
- structure de la chaîne de sauts démontrée dans le builder (`thg_project.py`) :
  chaque segment alloué = `len(segment)+5`, texte + saut 5 octets vers le
  segment suivant ou la position du terminateur FE (`end = offset+length-1`) ;
  aucun FF nécessaire entre segments adjacents packés et le moteur ne lit
  jamais au-delà du saut (le texte adjacent apparent de `D19177E` est le
  segment voisin `D1917C1`, inoffensif) ;
- aller-retour des accents `<BYTE:xx>` démontré comme comportement établi et
  non défaut : `thg_codec.py` définit `ACCENTS`/`FR_CODES` (codes glyphe
  0xB0..0xCF dérivés de la police existante) ; 1852 brouillons préexistants
  les utilisent déjà.

Voisins hors périmètre, vérifiés au niveau octet dans la ROM puis laissés
intacts : `193442` (« Pass. », terminateur FF, 4 caractères alphabétiques sous
le seuil ≥6 de `candidates()`) et `0B9CD5` (« Badam », terminateur FE, 5
caractères alphabétiques, indice onomatopéique/effet sonore à côté des prompts
de Galgaga plutôt qu'une invite de conversation).

Preuve native des 28 racines (batch deux bras, 56 exécutions, 0 échec, rapport
curé `research/reports/prompts33_native_render.json`) : chaque racine passe par
le consommateur first_dialog du jeu (slot de racine ROM 0xA1BC3 réécrit en
saut `F8 06` vers la racine relocalisée), Mesen 2.1.1, 3600 images, hook
décodeur 0x84e3b8. Bras A : ROM diagnostique telle que construite, terminateur
FE préservé ; bras B : variante FF (saut terminateur réorienté vers l'octet FF
préservé 0xA1BDD, checksum recalculé, chaîne re-vérifiée jusqu'à la cible FF).
Démontré : 28/28 décodage natif des octets français dans les deux bras (trace
slot → racine → premier segment conforme à `p.encode`) ; 28/28 fenêtre visible
avec le texte français au bras B, persistante 3100–3600 ; au bras A, 0/28
racine ne garde une fenêtre ouverte après 3200 — 23/28 déjà fermées à
l'instantané frame 3100, 5/28 encore en plein dialogue à cet instantané
(lecture du terminateur FE aux frames 3096–3104 contre 3028–3089 pour les 23
autres ; coupe parfaite sur les 28) et fermées à 3200 : frame 3100 est un
instantané qui capture des résidus, le critère fiable du bras A est la
vérification soutenue 3200–3600. Pour ces 5 racines, frame 3100 bras A et bras
B identiques au pixel (`ImageChops.difference` bbox None) et montrant le texte
français. Le terminateur est le seul déclencheur de persistance de la fenêtre
pour ce consommateur — FE : la fenêtre se ferme et ne persiste jamais ; FF :
elle reste ouverte — comportement natif du moteur et non défaut du builder :
contrôle en place sur l'entrée anglaise FE d'origine sans relocalisation
(`d2544eda…`, aucune fenêtre), bisect Y chaîne contrôle + terminateur FE
(`40506f89…`, aucune fenêtre), bisect Z chaîne diag + terminateur FF
(`3b2eb802…`, fenêtre), candidate intact (`58df73df…`, fenêtre persistante
8176) et baseline EN (`aa330a62…`, fenêtre persistante 8389). Détecteur de
fenêtre calibré : bleu dialogue ~8100–9100 ouverte, 0 fermée, bande
post-dialogue pleine ~9834 sans texte. Limites démontrées : consommateur
first_dialog seul (les déclencheurs réels auberge/transaction/porte/quête et
leurs fenêtres restent sans preuve) ; la variante FF prouve la capacité de
rendu, pas le flux de scène en jeu ; `<F8:04…>` affiche «0 Giv» en scène
d'ouverture (variable non initialisée) ; ROM diagnostiques et variantes FF
preuve seule, jamais committées.

Non testé : les déclencheurs réels en auberge, transaction, porte ou quête ;
le moteur atteint 26 des 28 racines par un mécanisme autre qu'un pointeur CPU
3 octets (aucun candidat dans toute la ROM) ; comme le builder ne réécrit que
le slot de racine en place, un tel mécanisme continue de fonctionner s'il lit
via le layout `0F`+texte — non testé. Les frères différés de boutique
(`09E076`, `09E0FC`, `01514B`) restent non traduits et non construits. La
police 8 px de la liste d'articles/prix/Giv reste non identifiée ; les
fenêtres auberge/transaction peuvent l'utiliser.

## Tests actuels et limites

- 33 contrôles structurels relancés après la correction de l'invariant
  checksum de `check_project.py` (PASS) ; 61 contrôles éditeur et 69
  contrôles de commandes non relancés pour alpha32 : la barre du bas
  n'ajoute aucun champ éditeur.
- Toutes les retouches antérieures conservées ; vider les trois nouveaux champs
  reproduit alpha29 à l’octet près ; retouches isolées et dépassements testés.
- Six exécutions natives sur le SHA alpha30 : menu de combat, popup inventaire,
  retour au combat, menu principal, personnalisation/réglages, potion du monde.
  Pages4K VRAM normales/variantes exactes ; registres/DP des helpers préservés.
- Quatre captures de menus du monde identiques à leurs contrôles historiques.
- Les actions ALLIÉS/EXAMINER/FIN TOUR ont été testées sur le prototype aux mêmes
  ressources décodées, mais SHA ROM différent. Ne pas les décrire comme des tests
  d’action natifs sur le binaire alpha30 compilé. Fin de tour : HUD identique,
  animation transitoire différente ailleurs.
- Paquet alpha32 extrait : tous les hashes exacts (69 empreintes), IPS et
  ROM reconstruits à l'octet près ; aucune ROM ni sauvegarde dans l'archive.

Rapports courants (règle : une empreinte SHA256 du rapport égale la
reconstruction `d1178b68…` ou le candidat prouvé `c8a52327…`, ou rapport
générique) : `verification_construction.json` (relancé, `built_sha256`
alpha32), `verification_editeur.json` (générique),
`verification_barre_actions32.json`, plus `verification_paquet_alpha32.json`
(écrit après le ZIP, hors manifeste) et le rapport de portée
`verification_portee_alpha32.json`. Rapports alpha31 et alpha30 conservés
avec leur portée initiale : `verification_panneau_statut31.json` (preuve
native HUD, frame 53500), `verification_paquet_alpha31.json`,
`verification_portee_alpha31.json`, `verification_commandes_combat30.json`,
`verification_paquet_alpha30.json`, `verification_portee_alpha30.json`.
Les 49 contrôles du bandeau alpha29 ne sont PAS une nouvelle exécution
alpha31 ou alpha32.
Pas de parcours complet, pas d’audit exhaustif des consommateurs dynamiques des
cases09/0C, pas de certification de tous les combats, ni du vrai chargement CONTINUE.
Aucune régression observée dans les scénarios explicitement testés.

## Prochaine action utile

Commencer par REPRISE_LLM.md : reconstruction et état Git. L'alpha32 est
empaquetée et vérifiée (extraction propre, reconstruction IPS/ROM à l'octet
près). Le projet courant produit le candidat prompts33 `58df73df…` (vingt-huit
racines FE d'auberges, transactions, portes et quêtes traduites, construit
sur shop33 `d3d364f9…` lui-même construit sur le candidat alpha33 `3c09c0ec…`
deux-points HUD, prouvé nativement mais non empaquetés) ; ne pas les confondre
avec alpha32. Ne pas relancer `package_alpha32.py`, `package_alpha31.py` ni les
anciens empaqueteurs : ce sont des scripts de création ponctuelle, non
idempotents. `tools/verify_git_backup.py work/roms/en.sfc` ne passe qu'aux
commits d'empaquetage : il compare le manifeste alpha32 figé (`449c0e1`, 69
empreintes) à l'arbre courant, or `projet_fr.json`, `thg_editor.py`,
`thg_hud_status.py` et `GLOSSAIRE.md` portent déjà du contenu alpha33
(`f0d81e8`, `70500cb`). Recheck au niveau de `32f1db0` : les 69 empreintes
correspondent toujours à l'arbre de `449c0e1` (release alpha32 reconstruisible
depuis l'historique) ; le rapport `git_backup_verification.json` reste celui de
`449c0e1`. Ne pas « réparer » le manifeste : il est figé avec alpha32. Prochaine
occurrence réussie attendue au commit d'empaquetage alpha33.
Ensuite suivre la liste « next » de l'audit r7
(`labels_hors_panneau_audit32.json` / `boutique_prompts33.json`) : la boutique
est auditée au niveau ROM/script et cinq racines FE propres sont désormais
traduites et construites dans le candidat shop33 (`shop33_candidate.json`,
diff intégralement classifié) ; trois frères différés : `09E076` (chaîne de
sauts du prêtre non testée), `09E0FC` (racine opaque `<BYTE:0F>`), `01514B`
(inline sans consommateur localisé) ; les
fenêtres non observées sont à leur tour auditées au niveau ROM/script :
vingt-huit prompts FE curés (auberges, transactions, portes, quêtes), aucun
pointeur CPU 3 octets retrouvé pour 26 d'entre eux
(`unobserved_prompts33.json`, 0 échec), puis traduits et construits dans le
candidat prompts33 (`prompts33_candidate.json`, diff intégralement classifié,
chaîne de sauts et codes d'accent démontrés) ; preuve native des 28 racines
via le consommateur first_dialog (batch deux bras, 56 exécutions, 0 échec :
28/28 décodage et fenêtre française persistante au FF, 0/28 au FE) ;
politique des noms propres tranchée : Red/Blue conservés (`naming_policy33.json`,
0 échec) ; la barre du bas en bataille est démontrée nativement sur le
canonique (rien à capturer) ; les annonces N000/N001 et le bandeau
« COMBAT ! » sont déjà intégrés et affichés en français (audit r6) ; il reste
les descriptions d'objets à auditer. ATTAK/POWER/GUARD
(clôture documentaire) et anneaux colorés 0x14D..0x14F (écrasés par le
moteur, indifférents à la langue) sont clos. Rechercher les véritables
ressources et références japonaises avant d'ajouter des champs. Ne pas
recommencer les trois commandes déjà intégrées, les dix libellés HUD, les
deux-points HUD alpha33 déjà prouvés, ni la barre du bas ; les cinq racines
boutique et les vingt-huit prompts non observés sont déjà traduits et
construits, et les vingt-huit ont une preuve native via le consommateur
first_dialog (`prompts33_native_render.json`, 0 échec). Reprendre ensuite par
le traitement des frères différés de boutique (`09E076`, `09E0FC`, `01514B`)
et des voisins hors périmètre (`193442`, `0B9CD5`) ; la preuve native des
scènes réelles boutique/auberges/portes reste en attente d'une route de
capture. Continuer ensuite les lecteurs manquants, la
relecture en contexte, les zones et le parcours complet.

## Historique ci-dessous

Les sections suivantes sont des archives : leurs « livraison actuelle »,
« non livré », compteurs et prochaines actions ne remplacent PAS l’état alpha32
ci-dessus. Les prototypes alpha25/26 et descripteurs DMA en banqueFF sont invalidés.

## Historique : préparation du bandeau alpha29

Le ZIP alpha28 reste la livraison officielle. Les sources de travail ont évolué :
**le manifeste alpha28 ne correspond plus aux fichiers courants modifiés**.
Ne pas lancer les outils de snapshot/validation Git du paquet avant préparation
d'un nouveau manifeste. Le ZIP alpha28 et son état Git historique restent intacts.

Nouveau champ W000.message, famille `battle_banner`, dans Messages de combat.
Catalogue actuel :2804 répliques,773 autres champs,3562 brouillons français,
69 Messages de combat. `thg_battle_banner.py` et `battle_banner_font.json`
complètent compilateur/éditeur. Police bitmap en capitales françaises, grasse
inclinée,96 pixels maximum et une ligne ; la compression est vérifiée à l'export.
Le jeu japonais possède exactement le même BATTLE!! graphique que l'anglais.

Ressources : PC2FF02A,592 octets compressés/2304 décodés (72 tuiles4bpp),
PC2FF27A,114 octets/512 décodés (carte32x8). Pointeurs DF801A/801C, suivant801E
versF2EC. Carte : lignes3..6, colonnes10..21, palette2 inchangée. À l'écran,
rectangle x80..176/y63..95. Le nouveau dessin utilise les tuiles1..48 en ordre
ligne par ligne, sans modifier la tuile0 ni49..71. L'ancien T partageait une tuile :
ce partage ne convient pas à COMBAT !. Le réordonnancement conserve exactement
les pixels centrés et ramène la compression de593+114 à592+114 ; aucune ressource
ni aucun pointeur ne déborde/ne change. Ne pas déplacer le dessin pour gagner
un octet : la disposition correcte tient dans l'allocation native.

Candidat `work/treasure_hunter_fr_alpha29_candidate.sfc`, IPS et buildJSON.
SHA256 `d2f50ab89c2cdd9b9593fbe308043367d70a0ec422c902f18a2c383da1340341`.
Il est identique à l'octet au prototype rendu nativement. COMBAT ! mesure90 pixels.
Le delta avec alpha28 se limite aux deux ressources et au checksum ; palettes,
OAM et VRAM extérieure au bandeau sont identiques pendant l'annonce observée.
En vidant le champ, ou en écrivant BATTLE!!, on retrouve exactement l'alpha28 et
son bitmap original. Toutes les retouches antérieures ont été préservées.

Contrôles courants :33 structurels,57 éditeur,49 bandeau. Rapport
`outputs/treasure_hunter_fr/verification_bandeau_combat29.json` avec hashes et
portée. Le scénario `alpha29_banner_full_battle` termine54820 : annonces,
inventaire et conseil français fonctionnent ; les helpers existants préservent
registres/DP. VRAM/OAM/palette finales égales au contrôle alpha28. L'image54800
présente des différences transitoires d'animation : ne pas annoncer une identité
pixel par pixel de cette capture. Les autres types de rencontre restent à vérifier.

Une fixture indépendante traduit SEULEMENT le bandeau en « ÇA ! » : pas de police
de dialogue modifiée. Les49 contrôles vérifient les pixels natifs de chaque trait
accentué. Contre-exemple conservé `alpha29_banner_accent_only` : une ancienne
cédille trop basse était cachée par la tête d'un personnage. Le fichier corrigé
`alpha29_banner_accent_corrected` utilise une cédille à trois lignes, maxY29 dans
la cellule, entièrement visible. Le générateur de recherche reproduit cette
retouche. La valeur0 du bitmap est TRANSPARENTE : quelques pixels de personnage
peuvent apparaître dans les zones vides du rectangle, ce n'est pas une corruption.
Les trois couleurs de premier plan sont conservées exactement.

La police embarquée est du JSON : aucune dépendance Pillow ni police Windows
requise pour utiliser l'atelier. `research/scripts/build_banner_font29.py` emploie
Pillow et ARIALNBI.TTF seulement pour l'authoring ; ses résultats figés font foi.
`check_battle_banner29.py` teste aussi une vraie saturation compressée (BOÉFGGA,
91px), la restauration anglaise, une traduction isolée et les gardes de source.

Prochaine étape : préparer le paquet alpha29 avec le module ET le JSON de police,
actualiser les rapports pertinents et leur portée, extraire/reconstruire IPS et ROM,
puis vérifier un clone Git neuf. Ne pas relancer les anciens empaqueteurs en place.
Ensuite traiter ALLIES/STATS/END TURN et leurs consommateurs ; poursuivre le vrai
chargement CONTINUE, les autres lecteurs, l'extraction exhaustive et la relecture.

## Livraison actuelle alpha28 du 13 décembre 2026

`outputs/treasure_hunter_fr/Atelier_Treasure_Hunter_FR_alpha28.zip` :1 199 677 octets,
57 fichiers de contenu et leur manifeste. Les deux nouveaux modules sont inclus.
Le ZIP extrait reconstruit exactement IPS et ROM ; voir
`verification_paquet_alpha28.json`. ROM SHA256 :
`d75369bb2d9ce095977f794b8087ee3c3c3c6892a05569ea9494b558207c2552`.
Les anciens ZIPs sont intacts. Le manifeste de cette livraison décrit les sources
alpha28 ; les évolutions de travail ultérieures sont précisées plus haut. Les scripts d'empaquetage modifient docs/manifestes et ne sont pas
idempotents : ne pas relancer `package_alpha28.py` sur le produit préparé.

Catalogue :2804 répliques,772 autres champs,3561 brouillons français,
166 répliques dans Tutoriels et68 Messages de combat. Les30 conseils0E00 sont
intégrés, limités à2 lignes de216px. Les deux annonces N000/N001 sont retouchables
dans Messages de combat ; variables et commande F81E protégées, une ligne224px.
Leur module `thg_battle_announcements.py` utilise un allocateur borné banque84
pour les textes, et l'allocateur partagé banqueFF pour table/helper. Il n'utilise
plus les adresses de diagnostic. Les banques/pointeurs conditionnels sont gardés.
Le helper appelle d'abord l'original puis ne corrige que les sources sélectionnées.
L'absence de traduction n'installe aucun hook ; les retouches partielles laissent
les pixels du champ non traduit exactement identiques à leur contrôle anglais.

Contrôles actuels :33 structurels,54 éditeur,96 inventaire,106 conseils,
299 annonces (dont256 cas de calcul de colonne),22 retouches natives d'annonces,
14 titre,7 crédits,19 graphismes de sauvegarde,19 lieux,39 personnalisation.
Ne pas additionner ces nombres comme couverture du jeu. La portée et le hash de
chaque rapport sont dans `verification_portee_alpha28.json`. Des rapports
historiques et les30 rendus forcés du candidat antérieur restent identifiés.
Le dernier trajet combiné depuis51930 affiche les annonces françaises puis
les conseils français après le menu d'inventaire : `alpha28_combined_battle_native`.
Titre et deux sélections, personnalisation, réaffectation et sortie par TERMINER
ont été revérifiés sur cette ROM. La persistance des touches après redémarrage
et le vrai chargement CONTINUE restent non certifiés.

Les annonces fonctionnent avec la valeur naturelle1 et la fixture255.
Retouches N000 seule, N001 seule et annonce sans aucune autre traduction :
lecteurs/registres préservés, capture du champ non modifié égale au contrôle.
La limite224px a été testée avec28 glyphes W : les28 cellules sont visibles,
boîte x16..240. Voir `verification_retouches_annonces28.json`. Ces fixtures ne
prouvent pas les autres conditions de combat ou les niveaux réellement atteints.

**Prochaine action utile :** implémenter les prompts de boutique identifiés en
r7 (sept racines FE à curer puis à relocaliser ; 01514B en place ou après
analyse de son consommateur), les prouver par une capture native de boutique,
puis auditer les descriptions d'objets et les lecteurs restants ; le bitmap
« COMBAT ! » et les annonces N000/N001 sont déjà intégrés (audit r6).
Continuer l'extraction exhaustive et la relecture
japonaise/française en contexte. Les30 conseils sont des brouillons ; seuls
deux déclencheurs sont observés naturellement, les28 autres n'ont qu'une
preuve de rendu provoqué.
Le jeu complet est toujours loin d'être certifié. Aucun critère de fin n'est réduit.

Les sections suivantes sont chronologiques : les mentions « non intégré »,
« non livré » et étapes de prototype y sont historiques. Cette section définit
l'état actuel de livraison ; les anciennes preuves gardent leur portée d'origine.

## Historique : livraison alpha27 du 13 décembre 2026

`outputs/treasure_hunter_fr/Atelier_Treasure_Hunter_FR_alpha27.zip` : 1 152 838 octets,
49 fichiers de contenu et leur manifeste. Le paquet extrait reconstruit IPS et ROM
à l'octet près ; voir `verification_paquet_alpha27.json`. SHA256 de la ROM :
`cce41a31326e56056403d0a4fc9bcc0eedd0310378b6db99d581cbbee2e51852`.
Aucune ROM ni donnée de sauvegarde n'est incluse. Les archives antérieures restent
intactes. La portée de chaque rapport est indiquée dans
`verification_portee_alpha27.json` : interface/réglages/confirmation historiques,
contrôles actuels des autres composants, preuves natives ciblées et leurs limites.

Les 13 commandes V000..V012 sont maintenant dans l'éditeur et le compilateur.
Le titre, les crédits et les touches ont été revérifiés sur cette ROM, y compris
la réaffectation et la sortie par TERMINER. Reconstruction du ZIP vérifiée.
Les scripts de création ne sont pas idempotents : ne pas relancer
`package_alpha27.py` sur des fichiers déjà préparés.

**Prochaine action utile :** poursuivre l'extraction des textes encore anglais de
transition de combat (`BATTLE!!`, `Grid level`, etc.), les autres mots graphiques
ALLIES/STATS/END TURN et le dialogue observé après sortie de menu. Examiner les
traces et lecteurs réellement actifs : ne pas supposer que les 2 774 racines
couvrent ces chemins. Puis intégrer ces nouveaux champs et leurs contraintes
dans l'éditeur, vérifier le japonais et tester les contextes natifs.
L'extraction exhaustive, la relecture et le parcours complet restent à faire.

## Intégration alpha28 en cours (sources différentes du ZIP alpha27)

Le module `outputs/treasure_hunter_fr/thg_battle_tutorials.py` admet explicitement
30 racines0E00 avec en-tête, longueur et SHA256 de source gardés. Le compilateur
les ajoute aux candidats existants sans rescanner tout0E. Les contraintes natives
sont déterminées par identifiant : deux lignes, 216 pixels sur chacune, même si
la source anglaise ne compte qu'une ligne. Une métadonnée modifiée ne peut pas
augmenter cette limite. L'éditeur les présente dans Tutoriels ; répartition des
lignes et annulation fonctionnent pour cette famille.

Catalogue courant : 2804 dialogues, 770 autres champs, 3559 brouillons français,
166 répliques dans Tutoriels. Toutes les retouches antérieures sont préservées.
Le nouveau catalogue et les sources sont encore en travail ; l'alpha27 reste le
ZIP distribué. Les hashes du manifeste alpha27 ne décrivent donc pas ces sources.
Ne pas lancer les outils de snapshot/reconstruction Git du paquet avant d'avoir
régénéré le manifeste d'une nouvelle livraison. Le ZIP alpha27 reste intact.

Contrôles actuels : `work/check_project.py`33, `work/check_editor.py`49,
`work/check_battle_tutorials28.py`106, `work/check_inventory_commands28.py`96. Ce dernier contrôle inventaire conserve sa comparaison alpha24 en vidant aussi les nouveaux tutoriels ; ne pas relancer aveuglément son ancienne version27. Le contrôle des conseils vérifie notamment le retour exact
à l'alpha27 quand les30 nouveaux champs sont vides, une retouche isolée qui
préserve les29 autres sources, les en-têtes/FF et limites2lignes/216px.
Candidat local `work/treasure_hunter_fr_alpha28_candidate.sfc`, avecIPS/buildJSON.
Le scénario naturel `alpha28_compiled_tutorials` termine54820 : texte français
visible à54800 et lecteurs de deux textes relocalisés observés avec retour au
FF original. Le rapport `verification_conseils_combat28.json` donne le hash exact.

Un lot de30 fixtures de rendu est préparé par `work/render_battle_tutorials28.py` :
chaque ROM diagnostique force un texte dans la fenêtre native observée02FB67.
Cela vérifie le rendu de tous les brouillons, PAS les30 déclencheurs naturels.
Le lot est terminé :30 exécutions, sortie0/frame54620, lecture de chaque corps
relocalisé et retour au FF observés. Les30 fenêtres ont été inspectées sur la
planche `research/evidence/battle_tutorials_contact28.png` : aucune coupure visible.
Rapport : `outputs/treasure_hunter_fr/verification_rendu_conseils28.json` ; Lua,
manifestes et captures sous `research/evidence/alpha28_render_*`. Ne pas confondre
ce test de rendu provoqué avec les déclencheurs naturels des28 autres conseils.
Les ROMs, dumps et savestates restent exclusivement locaux.

La prochaine source est également repérée :
`research/reports/battle_announcements_audit28.json`. PC0277C0 contient
`<F8:1E>Grid level  <F8:0401F30100>` ; la commande numérique doit être conservée.
PC027894 contient `<F8:1E>Let's kick some ass!`, japonais «すべての魔物をたおせ！！»
(« Éliminez tous les monstres ! »). Le00 à027893 appartient à la table précédente,
ce n'est pas une ligne vide du texte. Les pointeurs natifs sont écrits dans
18C1..18C3 avant appel84:E30D. Ces deux annonces ne sont PAS encore intégrées ;
il faut tracer leur affichage rapide et leurs contraintes. `BATTLE!!` reste à
cartographier. Puis préparer un paquet avec module supplémentaire, rapports,
manifestes et reconstruction, en conservant le ZIP alpha27 historique.

## Prototype des annonces de combat : centrage corrigé, non intégré

Les annonces sont préparées aux frames52247/52248 : le savestate52340 contient
DÉJÀ leurs images. Pour modifier/tester ce texte, partir de
`alpha25_cave_junction_east/route.state`51930 puis monter jusqu'à52340. Le pilote
accepte `world_idle battle_announcement_trace announcement_approach` avec
`corridor_probe`51930 ; il trace les entrées84:E30D et les lectures des sources.
Le point52340 reste utile pour les autres tests, mais ne prouve pas une nouvelle
annonce. Les lectures anciennes vides étaient dues à cette initialisation cachée.

Deux essais sont invalidés : redirectionF806 en place (le traitementF81E relit
l'entrée à partir de18C1 et perd la bonne source), puis pointeurs seuls (la
consigne française dépasse20 caractères et le centrage natif déborde).
Conserver ces contre-exemples `alpha28_announcements_french_probe` et
`alpha28_announcements_direct` sans les qualifier de fonctionnels.

Le prototype correct utilise deux pointeurs courts EN banque84 : opérandes
PC02778D/027792 pour le niveau,0277A8/0277AD pour la consigne. Les banques à
027797/0277B2 restent84 ; le dernier chargement de banque est partagé avec un
autre chemin et ne doit pas être modifié globalement. Sources originales intactes.
Diagnostic seulement : nouveaux textes aux PC027900/027920, helper0278A8 et
table256 colonnes027CC3. Tous les octets étaient FF dans le candidat et la source.
**Remplacer ces adresses fixes par des allocations protégées avant livraison.**

Textes : `<F8:1E>Niveau de grille  <F8:0401F30100>` (DEUX espaces avant le nombre),
et `<F8:1E>Éliminez tous les monstres !`. Préserver les commandes, la variable
8bits7E01F3 et les FF. Les pointeurs initiaux précèdent84:E30D ; F81E les avance
de2, donc le helper reconnaît la source relocalisée+2 et sa banque.
Le centrage natif84:E394 calcule(20-nombreDeGlyphes)/2, pas la largeur en pixels.
Le hook PC0263AE remplace le JSLDFFFCA par un helper de72 octets qui appelle
D'ABORD l'original, puis conserve A/X/Y/P/DBR/SP et toute la DP, et corrige seulement
18C9 pour les DEUX sources reconnues. Les autres sources gardent le comportement
original. La position native commence à8 pixels : colonne arrondie calculée avec
`(240-largeur+8)//16`, puis le rendu ajoute8 pixels. Pour le niveau,256 colonnes
pré-calculées utilisent les largeurs de chaque chiffre réellement affiché ; on ne
réserve pas toujours trois chiffres. Les numéros1 et255 sont observés correctement.

Scripts : `prototype_battle_announcements_direct28.py`,
`prototype_battle_center28.py`, `verify_battle_center28.py` dans research/scripts.
Rapport `research/reports/battle_center_verification28.json` :22 contrôles réussis,
registre/DP préservés, capture et mémoire vidéo finale du fallback comparées.
Une différence transitoire d'animation de sprite à52900 subsiste dans le fallback ;
les captures52300/52500/53100 et VRAM/OAM/palette finales sont identiques.
`research/evidence/battle_announcements_center_contact28.png` montre le contrôle
anglais, le français niveau1 et le français avec valeur255 injectée.255 est une
fixture de largeur, pas un niveau atteint en jeu. Les ROMs et dumps restent locaux.

Prochaine étape : intégrer DEUX champs séparés dans Messages de combat, avec
validation des commandes/largeur et édition partielle, allocation sûre et garde
du hook partagé ; tester traduction vide/partielle et les autres contextes du
centrage. Puis finir le paquet alpha28. Le catalogue produit reste pour l'instant
3559 brouillons/30 conseils supplémentaires ; les annonces n'y sont pas encore.
`BATTLE!!` est toujours un graphique anglais à traiter séparément.

## Recherche alpha28 : 30 conseils de combat supplémentaires

Le catalogue `research/reports/battle_tutorials_audit28.json` contient 30 textes
anglais/japonais/français alignés par adresse ET en-tête de script identique.
Sources PC02FAA0..02FF15, scripts `8A010D30440E00` (un cas `0D90040E00`).
Ils utilisent événement0E00, pas le marqueur0F de l'extraction actuelle : aucun
ne chevauche les 2774 candidats existants. Voir `audit_battle_tutorials28.py`.
Les 30 traductions sont des brouillons de recherche, PAS encore dans le projet.
Le japonais diffère notablement de l'anglais : ordre de vitesse (02FBC5), coût
des cases sans grille (02FDDC), attaque derrière une BGUARD faible (02FCBE),
priorité aux attaques multiples/invocations (02FEEA), etc. Les kanji non identifiés
restent explicites dans la référence ; ne pas prétendre avoir une table complète.

Le prototype `prototype_battle_tutorials28.py` redirige deux textes via F806,
retour au FF original, sur la base alpha27. ROM locale
`work/diagnostics/alpha28_tutorial_probe_2lines.sfc`, SHA256
`e9bb08839d51b924463c8253263cdf4cf8c6e15bf5633976ef1021dd05d47a23`.
Le trajet naturel depuis52340, menu/inventaire puis fermeture, affiche correctement
« À toi de jouer ! Tu peux agir / tant qu'il te reste assez d'ACT ! ».
Les traces montrent lecture des deux flux relocalisés et retour aux FF originaux.
Preuve : `research/evidence/alpha28_tutorial_reader_2lines`, frame54800, sortie0.
**Limite native découverte : seulement DEUX lignes visibles.** Le premier essai
à trois lignes lit tout mais masque la troisième : conserver son contre-exemple
`alpha28_tutorial_reader_probe`. Ne pas appliquer la limite des dialogues standard.
Les brouillons sont bornés à216 pixels par ligne et deux lignes.

Prochaine étape : intégrer ces 30 racines supplémentaires au catalogue/compilateur
avec garde de source et limite2lignes, catégorie Tutoriels, sans rescanner tout0E
comme du texte. Préserver toutes les retouches existantes via refresh_project.
Réutiliser les allocations et la redirection de flux du compilateur (l'adresse
fixe3E0000 du prototype est réservée au diagnostic). Tester compilation vide,
retouche partielle, traduction complète, bornes et affichage naturel avant paquet.
L'annonce de combat et les autres mots graphiques restent à cartographier.

Les sections suivantes conservent le détail chronologique de la préparation
alpha27. Les mentions « non livrée » et actions déjà réalisées y sont historiques ;
la présente section définit l'état de livraison actuel.

## Point de reprise prioritaire : alpha27 en cours, non livrée

Cette section remplace les anciennes conclusions alpha26 ci-dessous. La dernière
livraison reste **alpha24**, mais les sources de travail ont évolué : ne pas les
présenter comme le contenu exact de son ZIP. Le catalogue courant contient 3 529
brouillons, 770 champs hors dialogues et 77 champs de menus (76 renseignés).

L'intégration de 13 commandes d'inventaire dans le compilateur et l'éditeur est
présente dans `outputs/treasure_hunter_fr/thg_inventory_commands.py`,
`thg_project.py`, `thg_editor.py` et `projet_fr.json`. Identifiants V000..V012,
famille `inventory_commands`, catégorie menus. Les dix premiers verbes occupent
au maximum 32 pixels, DONNER/LANCER/JETER 24 pixels.

Le candidat local est `work/treasure_hunter_fr_alpha27_candidate.sfc`, avec son
`.build.json` et son IPS. Ce candidat n'est **pas** une livraison validée.
`work/check_inventory_commands.py` a réussi 96 assertions sur sa dernière version ;
le rapport est `outputs/treasure_hunter_fr/verification_commandes_inventaire.json`.
Les derniers contrôles structurels (33) et éditeur (45) précèdent la dernière
correction du module : les relancer. Aucun ZIP alpha27 n'a été publié.

### Architecture actuelle et erreurs à ne pas réintroduire

Conserver la police native de 4 096 octets. Quatre pages immuables sont stockées
en ROM banque FF : variante brute/convertie et normale brute/convertie.
Aucun tampon supplémentaire de décompression en WRAM : ces zones servent aussi
au terrain et aux modèles en combat. Les descripteurs DMA sont en **banque 82**.
Le lecteur natif 80:B5C9 utilise la banque du descripteur pour ses écritures dans
la file DMA : une banque FF ne possède pas les miroirs WRAM bas requis. Un tel
prototype incrémentait la file sans écrire les bons transferts ; ses captures
partielles ne prouvent donc pas que la police avait réellement été chargée.
La source bitmap peut, elle, rester en FF.

La file DMA s'exécute en ordre inverse. Le module fusionne les transferts de la
même page pour conserver le dernier contexte et éviter deux transferts de 4 Ko
pendant la même interruption. Il vérifie le compteur de génération de la file.
Les hooks sont aux PC 0169A4 (entrée), 010096 (sortie modale), 01024A (sortie racine).
Les helpers conservent registres, pile et DP 3B..4C. La restauration s'appuie sur
les modules natifs 0A/0C et la pile d'états, sans nouveau drapeau global.

La dernière preuve native pertinente est
`work/emulation/alpha27_compiled_battle_frog_fixed` : menu RELÂCHER / DONNER /
LANCER / JETER correct, terrain et HUD visibles, trace de préservation des registres.
Les dossiers similaires sans suffixe `_fixed`, et les anciens `alpha27_romdma_*`,
précèdent la correction des descripteurs : ne pas les certifier comme preuve du
chargement de police actuel. Le prototype alpha26 utilisant les tampons WRAM et
sa restauration limitée aux réglages sont également abandonnés.

### Vérifications supplémentaires du 13 décembre

Le candidat SHA-256 `cce41a31326e56056403d0a4fc9bcc0eedd0310378b6db99d581cbbee2e51852`
a été testé dans sept scénarios natifs. Le vérificateur
`research/scripts/verify_inventory_native27.py` réussit 38 assertions ; son rapport
est `outputs/treasure_hunter_fr/verification_inventaire_native27.json`. Les images,
manifestes et traces sont sous `research/evidence/alpha27_current_*` (les dumps
complets restent locaux). BOIRE, retour vers personnalisation et traduction
partielle anglaise sont inspectés. Utilisation/don/jeter et sortie combat ont
un inventaire, une VRAM finale complète et une capture finale identiques aux
contrôles alpha24 correspondants. Les quantités sont 7/8, 7/9, 7/8 et 8/8.
La page finale de sortie combat est comparée au contrôle, pas supposée égale à
la police normale : d'autres graphismes natifs réutilisent cette mémoire.
Les quatre glyphes de repli DF8020 testés correspondent aux pixels natifs.
Les contrôles structurels, éditeur et commandes ont été relancés avec succès
(33, 45, 96). Ces résultats ne remplacent pas le test dédié de fusion DMA,
les autres chemins d'interface ni la validation d'une nouvelle livraison.

### Contrôle dédié de la file DMA, 13 décembre

`research/scripts/verify_inventory_queue27.py` réussit 51 assertions sur quatre
exécutions natives du même candidat. Rapport :
`outputs/treasure_hunter_fr/verification_file_dma27.json` ; traces, Lua exécuté et
manifestes : `research/evidence/alpha27_queue_*`.
La fixture ajoute un transfert valide d'ancienne police juste avant l'exécution
réelle du helper : le helper le remplace sans augmenter le nombre d'entrées,
pour le chargement ET la restauration, dans le monde et en combat. Les trois
transferts matériels observés suivent l'ordre variante/normale/normale, chacun
de 4096 octets, sans doublon par frame. Les fermetures inactives sont sans effet.
Le test ne force pas une NMI à chaque instruction et ne certifie pas tous les
entrelacements possibles. En combat provoqué, une lettre est affichée plus tôt
(différence de 22 pixels) ; VRAM finale complète, OAM et palette sont identiques
au trajet non provoqué. Ne pas annoncer une identité de capture dans ce cas.
La lecture de 2116/2117 n'est pas utilisée comme preuve de destination : ce sont
des registres d'écriture. La destination est prouvée par la file et le dump VRAM.
Les trois premiers points ci-dessous sont désormais réalisés pour les scénarios
mentionnés ; poursuivre l'audit des autres chemins et la préparation du paquet.

### Prochaines actions, dans cet ordre

1. Relancer `work/verify_fallback_primary_pixels27.py` avec une sortie courte :
   vérifier que les glyphes originaux Go/AIo prélevés dans DF8020 correspondent aux
   pixels natifs. Le résultat de la dernière exécution n'a pas été exploité.
2. Tester nativement le candidat actuel : BOIRE dans le monde, sortie vers réglages
   et personnalisation, utilisation/don/jeter, annulation en combat et traduction
   partielle (`work/alpha27_partial_equip.sfc`). Comparer la VRAM à la page attendue,
   les quantités d'objets au contrôle alpha24, puis vérifier la restauration.
3. Utiliser `compiled_inventory_trace` avec `inventory_exit_dp_trace` : les adresses
   des hooks viennent du `.build.json`. Les anciennes traces `romdma_trace` ciblent
   un autre prototype. Vérifier aussi la fusion des transferts et leurs tailles.
4. Relancer les contrôles structurels/éditeur et les contrôles pertinents du produit.
   Inspecter les images ; conserver les hashes exacts des ROMs testées.
5. Seulement après validation, produire un nouveau paquet incluant le nouveau module,
   régénérer son manifeste, extraire le ZIP puis reconstruire IPS/ROM à l'octet près.
6. Actualiser les copies de recherche et ce guide, committer puis pousser sur main.
   `tools/snapshot_research.py` attend actuellement le manifeste alpha24 : ne pas
   l'exécuter aveuglément pendant que les sources diffèrent de ce manifeste.

Les modes de test nommés `inventory_flow_give_cancel` et
`inventory_flow_discard_cancel` peuvent effectuer réellement le don/la suppression
avant B. Comparer les quantités ; leur nom ne prouve pas une annulation.

Pour le combat avec une nouvelle initialisation de police, charger le point
**avant combat** frame 52340 (`alpha25_cave_center_up/route.state`). Le point prêt
frame 53150 contient déjà une ancienne carte en cache. Les objets des fixtures
sont injectés : ne pas présenter cela comme une acquisition naturelle.

Des textes anglais de transition de combat et un dialogue après fermeture du
menu ont été constatés. Ils restent à extraire/traduire ; les 2 774 candidats
actuels ne garantissent pas la couverture de tout le jeu.

## Demandes explicites à préserver

- Conserver exactement **CONTINUE**, pas CHARGER.
- Conserver **NOUVEAU JEU** en entier et la même police pour les deux choix.
- Deux crédits centrés : **Traduction Française**, puis **5CUSTOMS**, dans la petite
  police de la ligne originale THG English Release.
- Le logo joint a été explicitement abandonné : ne pas le réintroduire.
- Fournir un éditeur et maintenir les familles de textes séparées.
- Sauvegarder le travail sur GitHub : https://github.com/spamkenny02/treasure .

## Fichiers de référence

| Fichier | Rôle |
|---|---|
| `outputs/treasure_hunter_fr/projet_fr.json` | Catalogue éditable actuel ; conserver les retouches |
| `outputs/treasure_hunter_fr/Atelier_Treasure_Hunter_FR_alpha28.zip` | Dernier paquet distribué |
| `outputs/treasure_hunter_fr/manifest_files.json` | SHA-256 des 57 fichiers du paquet |
| `outputs/treasure_hunter_fr/thg_project.py` | Extraction, validation, compilation et IPS |
| `outputs/treasure_hunter_fr/thg_editor.py` | Interface tkinter de retouche |
| `outputs/treasure_hunter_fr/thg_codec.py` | Glyphes, commandes, ROM source et encodage |
| `outputs/treasure_hunter_fr/thg_interface.py` | Mots graphiques des menus, réglages et touches |
| `outputs/treasure_hunter_fr/thg_lz.py` | Décompression et recompression bornées |
| `outputs/treasure_hunter_fr/thg_title.py`, `thg_credits.py` | Choix du titre et petite police des crédits |
| `outputs/treasure_hunter_fr/thg_graphics.py`, `thg_places.py` | Sauvegarde/confirmation et noms de lieux |
| `research/reports/inventory_actions_audit25.json` | Preuves du prototype d'inventaire dans le monde |
| `research/reports/inventory_natural_battle_failure25.json` | Contre-exemple décisif en combat |
| `research/notes/SESSION_CHECKPOINT.txt` | Journal technique très détaillé, plus récent en tête |
| `research/SNAPSHOT.json` | Provenance, taille et hash des copies de recherche |

Le dépôt conserve également les anciennes livraisons alpha20 à alpha23. Ne pas
confondre leurs rapports avec la portée de l'alpha24. Les anciennes notes peuvent
contenir des hypothèses explicitement réfutées ensuite.

## Environnement et données locales

Racine de travail d'origine :
`C:/Users/UniKennY/Documents/ChatGPT/Translation`.
Exécuter les scripts depuis cette racine.

Sur cette machine, `work/` est une jonction vers
`C:/Users/UniKennY/Documents/Codex/2026-12-01/on-x20/work`.
L'ancien dossier `outputs/` à cet autre emplacement est périmé : **ne pas s'en servir
pour restaurer ou modifier le produit actuel**.

`work/` contient les ROMs personnelles, Mesen 2.1.1, savestates, diagnostics et preuves
intermédiaires. Il est volontairement absent de Git. Les sources textuelles de
recherche ont été copiées sous `research/`; les scripts y conservent souvent leurs
chemins `work/...`. Sur un clone neuf, reconstruire ces préconditions avant de lancer
les tests natifs. Ne pas prétendre avoir vérifié un test sans ses fixtures.

Python 3.10+ standard suffit pour l'atelier ; tkinter pour l'éditeur. Quelques scripts
de recherche utilisent Pillow. Aucun contrôle clavier/souris du bureau n'est nécessaire :
les tests utilisent Mesen en mode headless. Une interruption antérieure de l'utilisateur
a exclu l'automatisation des entrées du bureau.

Base technique : ROM anglaise v1.0b2 Metalhawk / Obsolete Translations, sans en-tête.
Le japonais est la référence éditoriale. Les ZIP originaux sur D: restent intacts.
Ne jamais committer ROM, SRAM, savestate, émulateur ou fichiers temporaires.
Le hash de la ROM source est vérifié par le chargeur ; voir `inventaire_roms.json`.
ROM reconstruite alpha24 :
`2e27835f77b0f0ff254811a511d8ad8032d1371dc357a054a4ebeb988e0c3d30`.

Exemple de reconstruction, depuis la racine, avec une ROM locale autorisée :

```powershell
python outputs/treasure_hunter_fr/thg_project.py build <ROM_EN> outputs/treasure_hunter_fr/projet_fr.json work/rebuild.ips --rom-output work/rebuild.sfc
```

## Historique technique : l'inventaire

Le japonais distingue dix verbes contextuels que l'anglais a largement remplacés
par USE. Le prototype les rétablit : ÉQUIPER, RETIRER, ENFILER, ENLEVER, REVÊTIR,
BOIRE, UTILISER, MANGER, RELÂCHER, OUVRIR ; plus DONNER, LANCER et JETER.

Les sources sont documentées dans `inventory_actions_audit25.json` :

- Table de 25 pointeurs courts, PC `016A63..016A94`, banque CPU82.
- Dix groupes de verbes originaux, PC `016A95..016ABC`, avec alias selon le type d'objet.
- `016ABD..016AC0` : marqueur désactivé `---`, à conserver.
- `016AC1..016AC4` : JETER, trois glyphes plus FF ; préserver le terminateur.
- Références graphiques HAND/TOSS/DROP dans DF9BB2 : PC décompressés `0170`, `01E4`,
  `01F0`, seconde moitié à `+0040` ; trois cases disponibles pour ces commandes.
- Les captures réelles montrent ÉQUIPER pour la dague, BOIRE pour une potion,
  ENFILER pour des chaussures. La grenouille est désactivée hors combat.

### Essai alpha25 à ne pas livrer

Les scripts importants sous `research/scripts/` :
`prototype_inventory_extended25.py`, `inplace_font_probe25.py`,
`prototype_all_inventory25.py`, `verify_inventory_prototype25.py`.

L'essai étend la police de 4096 à 8192 octets, puis occupe VRAM E000..FFFF.
La recompression de 2821 octets ne tient pas dans l'ancien emplacement de 2656.
Le réagencement borné conserve la ressource DF8020 intacte (1734 octets) et déplace
la police à DF86E6, avec 3384 octets disponibles jusqu'à DF941E. Le pointeur DF8002
change ; le suivant DF8004 ne doit pas bouger.

Dans le monde, le convertisseur partagé CPU82:AB94 est cloné pour convertir sur place
7E2000..7E3FFF, puis le descripteur PC104A2 transfère8192 octets vers VRAM E000.
Les8192 octets vidéo ont été comparés exactement au résultat attendu.

**Ce succès partiel ne vaut pas validation en combat.** Le prototype avec transfert
étendu du descripteur brut PC10497 corrompt le terrain, les sprites et le HUD pendant
le menu d'inventaire d'un combat réel. Le contrôle alpha24 avec les mêmes entrées reste
correct. Le conflit exact entre cache WRAM et propriété de VRAM F000 reste à isoler.
Ne pas qualifier F000 de mémoire libre.

Piste historique (désormais remplacée par alpha27 ci-dessus) : conserver une police de4096 octets et charger une variante d'inventaire
ou seulement le mot actif dans des cases graphiques compatibles, avec restauration
à la sortie. Un seul des dix verbes contextuels est visible à la fois : il n'est pas
nécessaire de conserver les treize mots simultanément en VRAM. Stocker leurs bitmaps
en ROM est possible. Étudier l'entrée/sortie d'inventaire et les transferts natifs avant
un nouvel essai. Puis intégrer ces champs dans l'éditeur, tester les retouches isolées,
les alias et les états équipés/déséquipés.

## Combat naturel désormais disponible

Sur la machine d'origine :

- Avant combat : `work/emulation/alpha25_cave_center_up/route.state`, frame52340.
- Premier tour prêt : `work/emulation/alpha25_first_battle/route.state`, frame53150.
- Lire le `route_frame.txt` correspondant : la capture à FF77 peut se produire quelques
  frames après la cible demandée. Utiliser `route_step25.py` pour lire la frame réelle.
- Ces points proviennent de déplacements normaux avec la ROM alpha24 inchangée,
  depuis la grotte et sa statue de sauvegarde, sans déclencheur de combat ajouté.
- Les anciens essais `alpha18_combat_window` injectaient un lecteur de message :
  ils ne constituent pas une preuve de combat naturel.

Le pilote `run_mesen.py` accepte `battle_menu_hold` : X sur deux frames puis A désactivé.
L'ancien A automatique fermait le menu de combat trop vite pour les captures espacées.
`battle_items_hold`, `inventory_both`, `inventory_first_78` permettent le test de police
avec des objets injectés dans les deux inventaires. C'est une fixture diagnostique,
**pas une acquisition naturelle ni une preuve des effets en jeu**.

Preuves à examiner en priorité :
`alpha25_battle_menu_hold`, `alpha25_battle_frog_fr`, `alpha25_battle_frog_control24`.
La capture fautive et son contrôle sont conservés dans `research/evidence/`.

## Tests et précautions

Alpha24 : 33 contrôles structurels,42 éditeur,43 interface,29 réglages,39 personnalisation,
19 graphismes de sauvegarde,19 lieux,14 titre et7 crédits. Les rapports du paquet indiquent
leur portée. La reconstruction depuis le ZIP doit reproduire IPS et ROM à l'octet près.

Les scripts `check_project.py`, `check_editor.py`, `check_interface.py`, `check_config.py`,
`check_custom.py`, `check_graphics.py`, `check_saved_locations.py`, `check_title.py` et
`check_credits.py` sont copiés sous `research/scripts/`. Certains noms de fichiers
candidats sont codés en dur : les adapter explicitement avec des fixtures identifiées.
Un ancien rapport vert ou un nombre de champs ne certifie pas une nouvelle ROM.

Pour Mesen : exiger un code de sortie0, la frame terminale, les hashes ROM/script/core,
les données natives pertinentes et une inspection des captures. Les savestates se créent
sur un callback d'exécution CPU, pas endFrame (blocage connu). `cpu.pc` est16 bits ;
ajouter `cpu.k` pour retrouver la banque. Vérifier les signatures et les bornes avant
chaque écriture, et normaliser le checksum de toute vraie livraison.

Pièges établis à préserver :

- C035..C039 doivent utiliser `far_stream`, pas le dictionnaire natif imbriqué.
- Les commandes, icônes, variables et terminateurs FE/FF doivent conserver leur ordre.
- Le bestiaire copie au maximum10 octets pour un nom,80 pixels ; d'autres moteurs
  ont d'autres limites. La police des sauvegardes est indépendante et sans accents.
- Ne pas réutiliser un FF de fin de chaîne comme espace libre. Les allocateurs proches
  doivent réserver les sources, y compris les terminateurs et les autres familles.
- SAVE et DASH avaient été mal lus SHOW/CASH dans certaines anciennes notes.
- SELECT de l'écran des touches signifie valider, pas le bouton physique Select.
- Les scripts d'empaquetage et de checkpoint ne sont souvent pas idempotents.

## Travail restant et critère de fin

Après l'inventaire : autres libellés graphiques (ALLIES, STATS, END TURN, transition de
combat et ses textes anglais), autres chemins d'affichage, preuve d'extraction exhaustive,
relecture française/japonaise en contexte, cohérence du glossaire, menus, combats, zones,
sauvegardes et parcours complet. Le chemin réel de chargement via CONTINUE reste à certifier.

Ne marquer l'objectif terminé qu'après une vérification de ces exigences à l'échelle
réelle du jeu, avec un outil retouchable et un paquet reproductible. Écrire les limites
observées ; ne pas convertir des prototypes ou des brouillons en certification implicite.

## Git et reprise

Le dépôt demandé est `https://github.com/spamkenny02/treasure`, branche `main`.
Consulter `git status`, `git log -5 --oneline` et ce guide, puis inspecter les fichiers
actuels avant de reprendre. Committer les changements vérifiés et les recherches
explicitement marquées comme telles ; ne jamais pousser une ROM ou forcer l'historique.

## Alpha45 — chaîne de pointeurs dialogue/NPC (19 décembre 2026)

Analyse statique des deux ROM sources exactes, empreintes toujours conformes. Une table de placements/objets marquée AD 90 a été identifiée en banque CPU 85:E1C8 (102 entrées, 86 pointeurs non nuls). Ses pointeurs 24 bits conduisent à des tableaux d'enregistrements de 7 octets : mode, flags, offset texte 16 bits, pointeur sprite/portrait 24 bits (souvent en banque 83). 42 tableaux ont été décodés, soit 490 descripteurs.

Quatre racines 0F auparavant absentes du catalogue sont maintenant référencées par ces descripteurs et ajoutées au projet en statut todo : D061AB6, D1A53BA, D1B538C et D2DB3C7. Elles ne sont pas traduites. D'autres cibles (D0DB088, D207F04, D23B3B3, D255392) restent ambiguës et ne sont pas importées.

Limite importante : le descripteur ne stocke que l'offset texte sur 16 bits, pas la banque. Plusieurs banques peuvent donc donner une lecture plausible au même offset. Il faut une trace en jeu pour connaître la banque réellement sélectionnée. Le script Mesen research/scripts/trace_event_dialogue_banks.lua enregistre le pointeur 24 bits lu par le moteur, le PC/DBR et les variables de contexte. Charger une sauvegarde juste avant de parler à un PNJ, lancer ce script, effectuer l'interaction, puis transmettre les fichiers event_pointer_reader.tsv et event_pointer_setup.tsv.

Aucune ROM n'est recompilée à cette étape : aucune traduction française nouvelle n'a encore été saisie.