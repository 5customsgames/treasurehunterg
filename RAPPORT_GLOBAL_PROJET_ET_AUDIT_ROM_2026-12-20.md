# Treasure Hunter G — rapport global du projet et cahier des charges d'audit ROM

**Date :** 20 décembre 2026  
**Branche examinée :** `alpha46-first-npc-runtime-trace`  
**Dépôt :** `spamkenny02/treasure`  
**Objet :** transmettre à un autre outil/LLM (notamment Claude) une vue consolidée du projet et lui confier une recherche exhaustive, reproductible et prudente des textes encore absents de la traduction française.

> **État sans ambiguïté : le jeu n'est pas entièrement traduit.** Le catalogue est important, l'éditeur et le pipeline IPS sont déjà bien avancés, mais la couverture complète de tous les moteurs de texte et de tous les scripts du jeu n'est pas démontrée. Les quantités de lignes françaises ne doivent jamais être présentées comme un pourcentage de couverture du jeu.

---

## 1. Résumé exécutif

Le projet vise deux livrables complémentaires :

1. Une traduction française jouable de **Treasure Hunter G** (SNES / Super Famicom), fidèle au sens japonais et techniquement construite sur la ROM anglaise patchée v1.0b2.
2. Un atelier Python avec interface graphique permettant d'extraire, classer, corriger, vérifier et compiler les textes et certains éléments graphiques, puis de produire des patchs IPS pour les ROMs US et japonaise.

Le travail déjà accompli couvre notamment :
- le moteur principal de texte, ses dictionnaires et ses références ;
- un catalogue de dialogues et tutoriels ;
- objets, équipements, objets clés, bestiaire et compétences ;
- menus, commandes d'inventaire et de combat ;
- HUD, barre d'action, écran titre, sauvegarde/chargement ;
- introduction et crédits de fin ;
- plusieurs ressources graphiques compressées et polices bitmap ;
- la génération d'IPS US → FR et JP → FR, avec contrôle d'identité des ROMs sources.

Le point bloquant actuel n'est plus simplement de traduire les lignes déjà répertoriées : il faut **prouver que tous les textes réellement utilisés par le jeu ont été découverts**. Le scanner de marqueurs `0F` a été utile pour constituer des pistes, mais il n'est pas une méthode exhaustive ou suffisamment fiable à lui seul. La prochaine étape doit combiner analyse statique des références, désassemblage 65816, analyse des tables de scripts/événements, décodage complet des dictionnaires japonais et observation dynamique dans Mesen.

### État mesuré dans le catalogue actuel

Fichier de référence : `outputs/treasure_hunter_fr/projet_fr.json`.

- **2 912 entrées** dans `entries`.
- **2 908 entrées** ont un champ français non vide.
- **2 891 entrées** sont au statut `draft`.
- **17 entrées** sont au statut `reviewed`.
- **4 entrées** sont au statut `todo`.
- Répartition des entrées : 2 882 famille `events`, 30 famille `battle_tutorials`.
- Catégories des entrées : 2 746 `dialogues`, 166 `tutorials`.

Ces chiffres concernent les entrées de cette collection, pas l'intégralité des chaînes, écrans ou ressources du jeu. Les assets graphiques et sections séparées (intro/crédits, etc.) ne sont pas inclus dans le simple compte `entries`. Le champ `reviewed` ne signifie pas que le texte a été vu dans toutes ses conditions naturelles de jeu.

Le fichier `outputs/treasure_hunter_fr/etat_projet.json` est une fiche d'état plus ancienne (version indiquée alpha 0.40, datée du 19 décembre) et ses compteurs de dialogues ne sont pas alignés sur le catalogue actuel. **Pour les nombres d'entrées, préférer le comptage direct de `projet_fr.json` et les rapports Alpha46 récents.** Ne pas reprendre aveuglément les anciens nombres du README, HANDOFF, LIRE_MOI ou des anciens rapports.

---

## 2. Identité des ROMs et règle de construction

Deux images sources ont été vérifiées par empreinte. Les empreintes portent sur les données ROM sans éventuel en-tête copieur de 512 octets.

| Base | Taille | SHA-256 | CRC32 | Checksum SNES |
|---|---:|---|---|---|
| Anglaise patchée v1.0b2 (Metalhawk / Obsolete Translations) | 4 194 304 octets (4 Mio) | `aa330a620d0091b82cccd22c2ac7580c8b78edae85a2f7076fafa918e697eb3b` | `41FF68C7` | `5B07` |
| Japonaise originale | 3 145 728 octets (3 Mio) | `683f5755fdce9c073561d5907f9182884eb203d4e52f84488440dd8dd8223005` | `3CCEED49` | `23A8` |

La base anglaise est une image SNES LoROM / FastROM. Les deux ROMs ne sont pas interchangeables pour la compilation.

**Règle fondamentale du pipeline :**
- compiler le français sur la ROM anglaise exacte de 4 Mio ;
- utiliser le japonais comme référence de sens, de vocabulaire, de segmentation et de contrôle ;
- pour le patch JP → FR, calculer un IPS entre la ROM japonaise originale de 3 Mio et la ROM française finale de 4 Mio construite depuis la base anglaise ;
- le résultat de l'application de l'IPS US et celui de l'IPS JP doivent être la même image française finale, octet pour octet.

Le module `thg_bases.py` refuse les ROMs inconnues et refuse la ROM japonaise comme base directe de compilation. Cette protection est volontaire : les tables et le moteur texte ne sont pas identiques.

**Les ROMs, ZIPs sources, SRAM, savestates, exécutables Mesen et dumps binaires temporaires ne doivent pas être ajoutés au dépôt.** Ils restent dans `work/`, dossier local ignoré par Git. Les scripts doivent accepter que ces ressources ne soient pas présentes sur un clone propre.

---

## 3. Architecture du dépôt et fichiers de référence

Le dépôt contient environ 1 668 entrées Git sur la branche examinée, dont une importante archive de recherche historique. Les dossiers utiles :

### Racine
- `AGENTS.md` : règles impératives de travail.
- `README.md` : présentation du dépôt, volontairement courte mais partiellement ancienne.
- `HANDOFF.md` : historique de reprise et précautions techniques ; lire son début et les sections les plus récentes.
- `REPRISE_LLM.md` : instructions de reprise détaillées, contexte historique et pièges connus.
- `RAPPORT_GLOBAL_PROJET_ET_AUDIT_ROM_2026-12-20.md` : présent document.

### `outputs/treasure_hunter_fr/` — atelier et données éditoriales actuels
Fichiers centraux :
- `projet_fr.json` : catalogue éditorial principal, français, statuts, notes, entrées et assets.
- `dialog_source_roots.json` : manifeste des racines sources du moteur événementiel ; empreinte source obligatoire, offsets autorisés, racines manuelles et preuves.
- `dialog_categories.json` : classement éditorial des racines.
- `observed_short_roots.json` : offsets courts observés.
- `jp_characters.json` : table de 365 caractères japonais/kanji connue dans cette version ; elle est partielle et ne doit pas être considérée comme un décodeur japonais exhaustif.
- `etat_projet.json` : fiche de situation historique, utile pour le périmètre mais plus ancienne que le catalogue courant.
- `inventaire_roms.json` : identités des deux ROMs sources.
- `GLOSSAIRE.md` : terminologie retenue et décisions éditoriales.
- `LIRE_MOI.txt` : mode d'emploi et description historique des fonctions.
- `thg_tool.py` : extraction des tables de dictionnaires et fragments.
- `thg_codec.py` : décodeur/encodeur principal, commandes, caractères, largeur de glyphes, police française et lecture japonaise partielle.
- `thg_project.py` : extraction structurée, catalogue, validation, allocations, construction ROM et IPS.
- `thg_editor.py` : interface Tkinter de retouche.
- Modules spécialisés : `thg_bases.py`, `thg_graphics.py`, `thg_lz.py`, `thg_cine.py`, `thg_title.py`, `thg_credits.py`, `thg_places.py`, `thg_places_banners.py`, `thg_interface.py`, `thg_inventory_commands.py`, `thg_battle_tutorials.py`, `thg_battle_announcements.py`, `thg_battle_banner.py`, `thg_hud_status.py`, `thg_bottom_bar.py`.

### `research/` — recherche, scripts et preuves
- `research/scripts/` : scripts d'analyse, d'extraction, de désassemblage, de tests et de prototypage.
- `research/reports/` : rapports JSON, résultats d'audits, captures et preuves.
- `research/evidence/` : éléments de preuve complémentaires.
- `research/catalog_history/` : historiques de catalogues.
- `research/SNAPSHOT.json` : snapshot de recherche.
  
Attention : de nombreux scripts historiques sont expérimentaux, non idempotents ou conçus pour une ancienne version de l'atelier. **Ne pas exécuter en masse les scripts `prepare_*`, `build_*`, `package_*`, `integrate_*`, `translate_*` ou anciens scripts de checkpoint sans les lire et vérifier leurs effets.** Certains peuvent écraser ou reconstruire des données. Les scripts d'analyse pure sont à privilégier ; tout script d'écriture doit cibler une copie de travail.

### `work/`
Données locales ignorées : ROMs, Mesen, savestates, captures et résultats temporaires. Pas de garantie de présence ni de structure identique sur une autre machine.

---

## 4. Architecture du moteur de texte connue

### 4.1 Encodage et dictionnaires

Le moteur n'est pas un texte ASCII/UTF-8 posé directement dans la ROM. Il utilise :
- des codes de glyphes compacts ;
- des tables de mots/dictionnaires ;
- des fragments réutilisables ;
- des caractères de contrôle et commandes ;
- des terminateurs et parfois des données variables.

Dans `thg_tool.py`, les tables statiques connues sont organisées comme suit :
- quatre tables de dictionnaire à partir de `0x300000`, espacées de `0x2000`, associées aux opcodes `FD`, `FB`, `FA`, `F9` ;
- onze tables de fragments à partir de `0x308000`, espacées de `0x8000`, associées aux opcodes `F7` jusqu'à `ED` ;
- jusqu'à 255 pointeurs 16 bits par table dans l'extracteur historique.

Le décodeur principal résout récursivement ces références. Les octets de texte visibles ne sont donc pas nécessairement contigus dans la ROM : une ligne peut être constituée de plusieurs références dictionnaire/fragments et de quelques caractères directs.

Le décodeur anglais est plus complet que le décodeur japonais. La vue japonaise connaît hiragana, katakana partiel, quelques signes et une table externe de caractères/kanji, mais les caractères non identifiés restent des marqueurs `<J:xxx>`. La table de kanji actuelle (365 entrées) ne permet pas de déclarer illisible ou non textuelle toute chaîne japonaise contenant des marqueurs inconnus.

### 4.2 Commandes et contrôles

- Les commandes `F8` sont de longueur variable.
- La table des longueurs est contrôlée par le code de l'engine à PC `0x0264C6` (table de paramètres consultée par `thg_codec.Decoder`).
- Les commandes doivent être conservées exactement lors de la traduction : elles peuvent représenter variables, nombres, icônes, paramètres, actions ou changements de mise en page.
- Le décodeur signale les contrôles `<F8:...>`, les références, les octets opaques et les terminaisons `FE` / `FF`.
- Les octets `FE` et `FF` sont des terminateurs selon les familles de chaînes ; ils ne sont pas interchangeables sans preuve.
- Les chaînes peuvent inclure des retours ligne encodés par `00`.

### 4.3 Racines de dialogues et faux positifs

Le scanner historique recherche des octets `0F` suivis d'un texte qui se décode avec une terminaison `FE` ou `FF`. Il constitue une bonne source de pistes, pas un désassembleur d'événements.

Risques déjà observés :
- `0F` peut être un octet au milieu d'une instruction, d'une table ou de données binaires ;
- un octet `0F` dans une référence dictionnaire peut être pris pour un marqueur d'événement ;
- un candidat qui commence à l'intérieur d'une autre chaîne et rejoint le même terminateur est un suffixe imbriqué, pas une nouvelle réplique ;
- des chaînes partagées, suffixes ou fragments peuvent apparaître comme des textes incomplets ;
- des ressources compressées peuvent se décoder accidentellement comme des fragments de phrases ;
- l'égalité des octets anglais/japonais au même offset ne prouve pas qu'il s'agit de données non textuelles : les deux ROMs peuvent interpréter ces octets via des dictionnaires différents ;
- l'inégalité des octets ne prouve pas non plus qu'il s'agit d'une vraie ligne de dialogue.

Le code de `candidates()` dans `thg_project.py` applique déjà un filtrage, un tri de chevauchement et un manifeste autorisé. Il faut conserver cette prudence : **aucun candidat ne doit être ajouté automatiquement au catalogue ou traduit sur la seule base d'un décodage plausible.**

### 4.4 Encodage français

La police principale dispose d'un pool de glyphes français étendu, avec accents et ligatures `œ/Œ`. Les caractères français sont encodés par les codes `B0..` définis dans `FR_CODES`. Les largeurs sont mesurées depuis les bitmaps, et les dialogues peuvent être répartis en lignes pour respecter la fenêtre du jeu.

Les fonctions de validation contrôlent notamment :
- caractères pris en charge ;
- commandes et tokens spéciaux ;
- terminaisons interdites dans le texte traduit ;
- largeur des lignes et ressources ;
- contraintes spécifiques aux assets et écrans ;
- cohérence des pointeurs et zones protégées.

### 4.5 Compression graphique

Le module `thg_lz.py` documente un format LZ natif :
- paquet littéral de 1 à 127 octets ;
- copie de 3 à 130 octets avec distance arrière de 1 à 256 ;
- octet zéro de fin de flux.

Le compresseur optimal existe pour limiter l'espace consommé. Il faut néanmoins distinguer ce format graphique connu d'autres ressources suspectes : toute séquence illisible ne doit pas être supposée compressée selon ce format sans preuve de son appelant et de son contexte.

---

## 5. Extraction des racines : acquis et limites

### 5.1 Manifeste actuel

`outputs/treasure_hunter_fr/dialog_source_roots.json` :
- empreinte source anglaise vérifiée ;
- **2 880 offsets** dans le manifeste ;
- deux racines manuelles ;
- sept offsets courts examinés ;
- sections de preuves, rejets, racines non indexées revues et racines vérifiées par pointeurs.

Le manifeste est une liste de racines candidates/acceptées, pas une preuve que tous les dialogues du jeu ont été découverts.

### 5.2 Audit Alpha39 / Alpha41 / Alpha46 : ne pas mélanger les instantanés

Les rapports ne décrivent pas tous exactement la même photographie du catalogue ou le même stade d'audit :

- `research/reports/alpha46_audit39_candidate_triage.json` : audit de 184 candidats historiques ; 40 sont déjà représentés dans le catalogue examiné, 144 ne le sont pas.
- Parmi ces 144, 141 ont les mêmes octets bruts dans les deux ROMs et restent **non résolus** ; trois ont des octets différents et ont été examinés comme données binaires/code, pas comme dialogues.
- `research/reports/unindexed_dialogue_review_alpha41.json` : un ancien instantané mentionnait 154 candidats complets restants après une autre phase de sélection. Ce nombre n'est pas directement additionnable aux 144 de l'audit Alpha46.
- Le rapport Alpha44 décrivait encore 145 candidats non indexés à octets identiques ; cette conclusion ancienne ne doit pas être reprise telle quelle. L'analyse Alpha46 corrige explicitement l'erreur de méthode : des octets identiques peuvent avoir des sens différents par dictionnaire.

### 5.3 Trois cas classés dans l'audit Alpha46

| ID | Conclusion | Motif |
|---|---|---|
| `D16C196` | Faux positif | Séquence de valeurs/contrôles structurée, pas de réplique autonome cohérente. |
| `D1CD111` | Faux positif | Enregistrement numérique/ressource, pas de texte autonome. |
| `D1EDD8E` | Faux positif confirmé par code | Le `0F F7 FC FF` apparent se trouve dans une zone de code/table de sauts ; la cible correspond à du code 65816, pas à une chaîne de texte. |

Le script reproductible `research/scripts/triage_candidate_code_targets.py` vérifie l'empreinte ROM, la signature du dispatcher, la table de sauts et les octets du faux candidat. Il ne fait pas une recherche globale ; il démontre un cas particulier.

**Conclusion pratique : les 141 candidats restants ne doivent ni être supprimés ni importés en bloc.** Ils nécessitent un meilleur décodage japonais, une preuve de référence/pointeur, ou une observation runtime.

---

## 6. Recherche par tables de pointeurs et événements : découverte Alpha45

Le rapport `research/reports/verification_alpha45_event_pointer_chain.json` a identifié une piste plus prometteuse que le simple scan de marqueurs :

### 6.1 Table de descripteurs de carte / objets

- table repérée à l'offset ROM `0x02E1C8`, adresse CPU `85:E1C8` ;
- 102 enregistrements de 14 octets ;
- signature récurrente `AD 90` ;
- 86 pointeurs 24 bits non nuls ;
- 53 cibles uniques ;
- 42 tableaux de descripteurs atteints depuis la table ;
- 490 descripteurs de 7 octets parsés ;
- un tableau explicite supplémentaire à `0x01C307`, contenant 97 descripteurs ;
- total exploratoire : 43 tableaux et 587 descripteurs.

L'interprétation comme table de placements/objets de carte est structurellement plausible mais doit rester décrite comme une hypothèse tant que le consommateur runtime n'est pas confirmé.

### 6.2 Descripteur de dialogue de 7 octets

Disposition observée :
- octet 0 : mode/layout (valeurs 01 à 04) ;
- octet 1 : flags (00 ou 80) ;
- octets 2–3 : pointeur texte 16 bits little-endian ;
- octets 4–6 : pointeur sprite/portrait 24 bits.

Les pointeurs de portraits fréquemment rencontrés incluent `83:C841`, `83:C8A1`, `83:C86D`.

**Problème majeur non résolu :** le champ texte ne contient pas l'octet de banque. Le même offset 16 bits peut donner des textes différents selon la banque active et le contexte d'exécution. Il faut retrouver la banque effective (contexte carte/script, registre DBR, état global ou autre mécanisme), pas choisir une banque arbitrairement.

### 6.3 Quatre racines candidates repérées

Le rapport Alpha45 a identifié :
- `D061AB6` ;
- `D1A53BA` ;
- `D1B538C` ;
- `D2DB3C7`.

Leurs signatures, terminaisons et liens structurels vers des descripteurs ont été vérifiés statiquement sur les ROMs fournies. Elles sont restées `todo`, car le décodage ou la lecture runtime n'était pas suffisamment probant.

### 6.4 Trace Mesen connue

Le lecteur générique observé est à PC `80:AE66`, avec pointeur source en direct page `$3E`. C'est un lecteur générique de données ROM, pas une routine exclusivement dédiée aux dialogues.

Lors du test d'ouverture de 1 800 frames :
- `D2DB3C7` a été lu 13 fois vers `DB:B3C6–DB:B3D2), à la frame 390 ;
- les trois autres candidats n'ont pas été lus ;
- les anciens hooks `84:E3B8` et `84:E30D` ont eu zéro hit et ne doivent plus être considérés comme des points d'entrée validés.

Une lecture par un lecteur générique ne prouve pas que le contenu a été affiché à l'écran. Il faut suivre le pointeur jusqu'au buffer, puis relier ce buffer au consommateur de rendu et à l'action de jeu.

---

## 7. Cas de référence : premier PNJ et alignement japonais

Le rapport `research/reports/verification_alpha46_first_npc.json` documente une interaction réelle avec le premier PNJ, à partir du savestate `treasure(1).mss`.

Résultat :
- les deux lignes affichées sont déjà dans le catalogue ;
- les vrais débuts de texte sont `D0A20BD` et `D0A20D2` ;
- les offsets `D0A20BC` et `D0A20D1` étaient les octets marqueurs `0F`, et non les débuts de texte ;
- le premier texte anglais est sémantiquement très différent du japonais ;
- la traduction française existante suit le sens japonais (argent de poche) et ne doit pas être remplacée par une traduction littérale de l'anglais ;
- la seconde réponse « Bien sûr ! » correspond au japonais ;
- la réaction `D0A2230` a été corrigée pour suivre le japonais : « Quoi ?! » plutôt qu'une précision anglaise sur une pièce cachée.

La capture runtime montre pourquoi la traduction ne peut pas se limiter à l'anglais : l'anglais patché peut lui-même contenir des adaptations ou des erreurs par rapport au japonais. Le japonais est la référence éditoriale de sens ; l'anglais est la base technique et le point de départ du décodage.

Le rapport `research/reports/first_npc_runtime_trace_alpha46.json` indique également :
- lecteur de texte observé : `84:E869` ;
- lecture de table de pointeurs : `84:E852` ;
- table CPU : `E1:8160` ;
- octets pointeur : `12 93` ;
- buffer texte résolu : `E1:9312`, offset ROM `0x309312`.

Cette trace est un excellent exemple de méthode à réutiliser : identifier le lecteur, suivre le pointeur, retrouver la racine source canonique et vérifier l'affichage effectif.

---

## 8. Périmètre fonctionnel déjà intégré à l'atelier

Les fonctions ci-dessous sont présentes à différents degrés de maturité. « Présent dans l'éditeur » ne signifie pas « tous les cas du jeu testés naturellement ».

### 8.1 Dialogues et tutoriels
- 2 746 entrées classées `dialogues` et 166 `tutorials` dans le catalogue courant.
- 30 tutoriels de combat ont été extraits et rendus dans des essais forcés ; seuls certains ont été observés naturellement.
- Des lots éditoriaux par lieux et événements sont conservés dans `research/reports/dialogue_batch_*.json`.
- Plusieurs racines sont encore des brouillons ; les déclencheurs, répétitions, branches et dialogues conditionnels ne sont pas tous validés.

### 8.2 Objets, équipements et objets clés
L'extraction d'inventaire décrit 138 enregistrements, 414 champs au total et 403 champs actifs (noms, descriptions, effets). Les champs sont séparés afin de permettre des retouches individuelles même quand plusieurs objets partagent une source. Des emplacements inutilisés ou des suffixes de description ne doivent pas être activés sans preuve.

### 8.3 Bestiaire
105 enregistrements de combat ; 102 noms ont des propositions françaises. Trois emplacements réservés sont conservés. Les rôles (personnage, ennemi, invocation, placeholder) restent en partie provisoires. Les rencontres naturelles et tous les noms dynamiques ne sont pas intégralement validés.

### 8.4 Compétences
40 slots, 34 paires distinctes et 80 champs (nom + effet/description). Des paires partagent des sources. Les noms et descriptions sont éditables ; l'apprentissage naturel et les effets en combat restent à tester.

### 8.5 Menus et interface
- 80 messages natifs recensés, 79 brouillons français ; un message est retenu pour analyse.
- Écran titre : « NOUVEAU JEU », « CONTINUE » conservé selon la préférence du projet, et crédits « Traduction Française » / « 5CUSTOMS » dans la petite police originale.
- Confirmation de sauvegarde : libellés et choix Oui/Non.
- Menu principal : OBJETS, TALENTS, RÉGLER, QUITTER.
- Réglages : curseur, combat, menu, début, mémoire, touches, base, perso, son, stéréo, mono.
- Personnalisation des touches : valider, attaque, course, annuler, terminer.
- Commandes d'inventaire : 13 champs.
- Trois commandes de combat éditables : ALLIÉS, EXAMINER, FIN TOUR.

### 8.6 HUD et barres
- 10 libellés de panneau de statut : NIV, PV, SP, ATTAQUE, VITESSE, GARDE AV, CRITIQUE, GARDE AR, ESQUIVE, FAIBLE.
- ACT et EXP sont conservés.
- Barre d'action du bas : PV remplace HP, ACT reste inchangé.
- Sémantique du japonais vérifiée pour SP, FAIBLE, GARDE AV et GARDE AR.
- Une vérification native documentée annonce 31/31 tuiles correspondantes, zéro échec, à la frame 53 500 pour le panneau de statut ; la barre du bas est également contrôlée sur les barres d'exploration et de portraits. Certains contextes de combat restent inférés ou non capturés sur le candidat final.

### 8.7 Messages de combat et bandeau
- 30 tutoriels de combat ;
- 2 annonces de combat éditables, mais les pointeurs natifs N000/N001 n'ont pas encore été recâblés d'après l'état historique : elles ne doivent pas être considérées comme intégrées au jeu ;
- bandeau « COMBAT ! » éditable et testé sur le premier combat, mais tous les types de rencontre ne sont pas validés ;
- 69 contrôles ciblés des commandes de combat documentés, sans validation de tous les consommateurs dynamiques.

### 8.8 Lieux, intro et crédits
- 28 noms courts de lieux pour les écrans de sauvegarde/chargement, chacun limité à deux lignes de huit caractères.
- Une police graphique dédiée de petite taille comprend 32 lettres accentuées et trois signes ajoutés ; vérification VRAM native documentée.
- 47 bannières de lieux ont des propositions mais restent inactives : le consommateur/lecteur runtime n'est pas identifié.
- Introduction : 20 lignes ; affichage français capturé dans Mesen sur la ROM candidate.
- Crédits de fin : 31 lignes ; leur affichage naturel à la fin du jeu n'est pas encore vérifié, faute de parcours jusqu'à la fin.

---

## 9. Éditeur et compilation

L'éditeur est une application Python/Tkinter, sans serveur ni dépendance tierce annoncée pour l'atelier de base (Python 3.10+). Le point d'entrée est `outputs/treasure_hunter_fr/thg_editor.py`.

Le moteur de projet (`thg_project.py`) :
- extrait les dialogues, tutoriels, objets, bestiaire, compétences, menus et messages de combat ;
- maintient les identifiants, offsets, longueurs, octets bruts, références et contrôles ;
- rafraîchit un catalogue en conservant les retouches, notes et statuts ;
- refuse les signatures/empreintes de sources inattendues ;
- valide les textes et assets avant construction ;
- gère allocations, tables natives, pointeurs, ressources graphiques et zones protégées ;
- construit la ROM et calcule les patchs IPS ;
- produit des rapports de build.

Le flux normal doit préserver l'historique du projet. Une extraction/actualisation ne doit jamais écraser silencieusement les traductions existantes. Les entrées orphelines doivent être réconciliées explicitement.

Le dépôt contient des archives historiques d'atelier jusqu'à `Atelier_Treasure_Hunter_FR_alpha37.zip`. Les versions anciennes ne sont pas toutes des références courantes. La documentation racine mentionne encore alpha32 comme livraison de référence, tandis que des travaux plus récents ont continué. Le candidat ROM Alpha43 a fait l'objet d'un test d'ouverture Mesen, mais **il n'y a pas de paquet d'atelier Alpha46 publié dans le dossier outputs au moment de ce rapport**. Ne pas inventer un numéro de version compilée plus récent.

---

## 10. Validation connue : ce qui est prouvé et ce qui ne l'est pas

### Prouvé / documenté
- Empreintes des ROMs US et JP vérifiées.
- Identité des bases imposée par le chargeur et le compilateur.
- Rebuilds de certains kits historiques à l'octet près.
- IPS US et JP testés sur des bases exactes à plusieurs étapes du projet.
- Introduction française affichée dans Mesen sur la candidate Alpha43 à la frame 1 800.
- Premier dialogue PNJ observé dans Mesen et ses racines reliées au catalogue.
- Structures de tables et descripteurs Alpha45 vérifiés statiquement.
- Panneau de statut, barres, menus et plusieurs écrans graphiques contrôlés par des tests ciblés.
- Cas de faux positifs spécifiques démontrés et retirés.

### Non prouvé / incomplet
- Exhaustivité de tous les textes du jeu.
- Couverture de tous les moteurs texte, tous les écrans, toutes les banques et tous les scripts événementiels.
- Décodage complet des caractères/kanji japonais.
- Banque effective de tous les pointeurs texte 16 bits présents dans les descripteurs.
- Déclenchement naturel de tous les dialogues, tutoriels, annonces et branches conditionnelles.
- Affichage naturel des 28 noms de lieux dans toutes les zones.
- Utilisation effective des 47 bannières de lieux candidates.
- Recâblage des deux annonces de combat.
- Crédits de fin vus dans une partie terminée.
- Parcours complet du jeu, toutes sauvegardes/chargements, tous combats, tous échanges et toutes scènes.
- Validation sur console physique.

### Mesen
Le travail récent a utilisé MesenCE 2.2.1 Linux x64 AOT / TestRunner. Un test headless de 1 800 frames a chargé la ROM anglaise, la japonaise et la candidate française Alpha43. Le prologue français a été rendu correctement. Le test ne valide que les écrans observés, pas le jeu entier.

Un savestate `treasure(1).mss` a servi à la trace du premier PNJ. Les savestates ne sont pas dans Git. Pour un nouvel audit, demander à l'utilisateur ou au poste de test une sauvegarde placée avant chaque scène pertinente, ou construire des scénarios de test déterministes.

---

## 11. Cahier des charges conseillé pour Claude : recherche exhaustive des textes manquants

Le but n'est pas de lancer un scanner naïf sur chaque octet et d'importer tout ce qui ressemble à de l'anglais. Il faut produire une **cartographie exhaustive des sources textuelles candidates**, avec preuve, provenance et niveau de confiance.

### Phase A — établir une base de travail sûre
1. Lire `AGENTS.md`, `HANDOFF.md`, `REPRISE_LLM.md` et ce rapport.
2. Identifier la branche et le commit ; ne pas travailler sur un vieux snapshot.
3. Vérifier les SHA-256 des deux ROMs exactes.
4. Copier les fichiers de travail avant toute modification.
5. Lire le catalogue `projet_fr.json`, le manifeste `dialog_source_roots.json`, les catégories, les rapports Alpha45/46 et les scripts d'analyse concernés.
6. Ne pas modifier le catalogue éditorial ni produire de patch tant que l'inventaire des candidats n'est pas validé.

### Phase B — inventaire complet de l'espace ROM
1. Cartographier toutes les zones de la ROM anglaise et japonaise : code, tables, données, banques, espaces libres, ressources compressées, polices, scripts et pointeurs.
2. Désassembler le code 65816 en s'appuyant sur les points d'entrée, tables de vecteurs, appels, sauts indirects et routines de lecture de données.
3. Identifier les fonctions qui lisent des pointeurs 16 bits ou 24 bits, les fonctions qui copient des octets vers WRAM/buffer et les fonctions qui envoient le texte au moteur de rendu.
4. Rechercher les tables de scripts/événements, les tables par carte, les descripteurs PNJ, objets, portraits, choix, dialogues conditionnels et textes de cinématiques.
5. Pour chaque table présumée, établir stride, nombre d'entrées, limites, banque, encodage, relations entrantes/sortantes et degré de confiance.
6. Ne pas assimiler automatiquement un pointeur à un texte : les pointeurs peuvent cibler des données, des fragments, du code ou des ressources compressées.

### Phase C — améliorer le décodage
1. Compléter le décodage japonais : dictionnaires, fragments, kanji, contrôles, commandes, terminaisons, variantes de banque.
2. Vérifier si les dictionnaires anglais et japonais ont les mêmes tables, les mêmes indices et les mêmes règles. Ne jamais conclure à partir de l'égalité des octets seule.
3. Construire un décodeur qui conserve les octets bruts, l'adresse source, les références récursives, les contrôles, le terminateur et la banque.
4. Décoder les flux compressés seulement quand le consommateur et la signature du format sont démontrés.
5. Distinguer une racine canonique, un suffixe, un fragment partagé, un alias, un message dynamique, un texte de menu, un texte graphique et un faux positif.

### Phase D — recouper toutes les sources
Pour chaque candidat, comparer :
- ROM anglaise et ROM japonaise ;
- dictionnaires et fragments réellement résolus dans chaque langue ;
- manifeste et catalogue existants ;
- références de tables et scripts ;
- contexte de la carte/événement/PNJ ;
- trace Mesen et buffer de texte ;
- captures ou rendu effectif quand disponibles.

Un candidat peut être classé :
- `confirmed_text_runtime` : affichage réel observé, racine canonique retrouvée ;
- `confirmed_text_static` : référence structurée valide, format et contexte établis, runtime encore à confirmer ;
- `probable_text` : décodage cohérent et contexte plausible, mais lien incomplet ;
- `fragment_or_suffix` : partie d'une chaîne plus large ;
- `compressed_resource` : ressource compressée identifiée, pas une racine texte brute ;
- `binary_or_code` : structure, instruction, table de saut, donnée ;
- `false_positive` : faux positif démontré ;
- `unresolved` : preuve insuffisante.

### Phase E — validation Mesen
1. Installer/identifier MesenCE 2.2.1 TestRunner ou une version compatible.
2. Définir les breakpoints sur les lecteurs identifiés, notamment `80:AE66`, et sur les lecteurs plus spécialisés découverts.
3. Enregistrer PC, DBR, registres, pointeur source, banque, offset ROM, contenu copié, destination WRAM et frame.
4. Suivre les données jusqu'à leur consommation par le moteur de rendu ; distinguer lecture de ressource et texte réellement affiché.
5. Tester plusieurs cartes, PNJ, événements, choix, combats, menus, cinématiques et états de progression.
6. Conserver les scripts de trace et les résultats JSON afin que chaque découverte soit reproductible.

### Phase F — livrables attendus
Claude devrait produire, sans écraser les fichiers existants :
1. Un scanner/inventaire ROM reproductible, avec contrôles d'empreinte.
2. Un catalogue JSON de candidats exhaustif, un candidat par ligne, comprenant au minimum :
   - ID stable ;
   - ROM et SHA-256 source ;
   - offset ROM et adresse CPU si connue ;
   - banque effective ou statut inconnu ;
   - octets bruts et longueur ;
   - terminateur ;
   - texte anglais décodé ;
   - texte japonais décodé, y compris marqueurs des caractères inconnus ;
   - références dictionnaire/fragments ;
   - table/record/pointeur parent ;
   - carte/événement/PNJ si connu ;
   - preuves statiques et runtime ;
   - catégorie et confiance ;
   - relation de chevauchement/suffixe/alias ;
   - statut de validation.
3. Une liste séparée des vrais textes absents du catalogue actuel.
4. Une liste des textes déjà présents mais mal alignés ou sémantiquement divergents entre anglais et japonais.
5. Une liste des faux positifs avec preuve de rejet.
6. Une liste des zones ROM et moteurs encore non analysés, pour rendre les angles morts explicites.
7. Un rapport synthétique de couverture par banque/table/moteur, avec chiffres vérifiables et limites.
8. Des tests automatiques de non-régression et des scripts Mesen nécessaires à la reproduction.

**Ne pas traduire ni intégrer automatiquement tous les candidats.** La priorité est de découvrir et prouver les sources manquantes. Les traductions viendront après validation de la racine, du contexte et du sens japonais.

### Prompt de mission directement réutilisable

> Tu travailles sur le dépôt GitHub `spamkenny02/treasure`, branche `alpha46-first-npc-runtime-trace`. Lis `AGENTS.md`, `HANDOFF.md`, `REPRISE_LLM.md` et `RAPPORT_GLOBAL_PROJET_ET_AUDIT_ROM_2026-12-20.md`. Ton objectif prioritaire est de cartographier de façon exhaustive les textes de Treasure Hunter G qui ne figurent pas encore dans `outputs/treasure_hunter_fr/projet_fr.json`. Ne te limite pas au scan de marqueurs `0F`. Analyse le code 65816, les tables de pointeurs, les scripts/événements, les banques, les dictionnaires, les fragments, les ressources compressées et tous les consommateurs de texte. Utilise la ROM anglaise exacte comme base technique et la ROM japonaise exacte comme référence sémantique. Les empreintes sont dans ce rapport et dans `thg_bases.py`. Les octets identiques entre ROMs ne prouvent pas qu'un candidat est faux ; un décodage anglais plausible ne prouve pas qu'il est affiché. Retrouve la banque effective des pointeurs 16 bits, suis les buffers jusqu'au rendu, et utilise Mesen pour confirmer les cas importants. Conserve les offsets, octets, références, contrôles, terminaisons et preuves. Ne modifie pas le catalogue éditorial, ne compile pas de ROM et n'importe aucune traduction avant d'avoir produit un inventaire de candidats reproductible, dédoublonné, classé par confiance, avec vrais textes manquants, faux positifs démontrés et zones non analysées. Travaille sur des copies, n'ajoute jamais ROM/savestate/exécutable au Git et ne lance pas aveuglément les anciens scripts de build ou migration. Commence par un plan d'audit, puis implémente des scripts d'analyse non destructifs et documente les résultats.

---

## 12. Prochaines priorités recommandées

Ordre recommandé :
1. **Cartographie de tous les consommateurs de texte** et de leurs pointeurs, pas seulement les racines `0F`.
2. **Résolution du contexte de banque** pour les descripteurs 7 octets Alpha45.
3. **Décodeur japonais complet** ou au moins suffisamment complet pour lever les ambiguïtés de dictionnaires/fragments.
4. **Audit des 141 candidats non résolus** du rapport Alpha46, sans les rejeter sur la seule égalité des octets.
5. **Recherche des autres moteurs texte** : UI bitmap, bannières, écrans de carte, dialogues de choix, scripts de cinématiques, textes compressés ou assemblés en RAM.
6. **Validation Mesen de chaque nouvelle famille de pointeurs**, puis ajout contrôlé au manifeste et au catalogue.
7. **Synchronisation documentaire** : mettre à jour README/HANDOFF/etat_projet une fois l'inventaire validé, en indiquant clairement la version réelle du build.

---

## 13. Décisions éditoriales et garde-fous à préserver

- Le japonais est la référence du sens lorsque l'anglais patché s'en écarte ; noter chaque divergence.
- Le français doit être naturel, cohérent et adapté à la place disponible.
- Conserver les commandes, variables, contrôles, icônes et marqueurs exactement.
- Ne pas renommer arbitrairement les personnages, lieux ou objets ; respecter le glossaire et les choix déjà actés.
- Garder « CONTINUE », « NOUVEAU JEU » et les crédits « Traduction Française » / « 5CUSTOMS » comme décisions actuelles du projet.
- Aucun logo ajouté.
- Ne pas écraser les retouches françaises lors d'une nouvelle extraction.
- Ne pas activer les bannières ou annonces tant que leur consommateur et leur câblage ne sont pas prouvés.
- Ne pas annoncer une validation complète sur la base de captures isolées ou de tests headless limités.

---

## 14. État Git au moment de ce rapport

- Dépôt : `spamkenny02/treasure`.
- Branche de travail examinée : `alpha46-first-npc-runtime-trace`.
- Branche par défaut GitHub : `main`.
- Le présent rapport doit être commité sur la branche de travail, sans fusion automatique vers `main`.
- Dernier commit de branche avant ajout de ce rapport : `2768d5d5fba7a8ad09a7f8bbe4c354857353dceb`.
- Dernier travail ciblé : rapport Alpha46 de tri des candidats, trace du premier PNJ, script de preuve du faux positif `D1EDD8E`.
- Aucun binaire ROM, savestate ou exécutable Mesen n'est inclus.

**Fichiers à ouvrir en premier par le prochain intervenant :**
1. `AGENTS.md`
2. `research/reports/alpha46_audit39_candidate_triage.json`
3. `research/reports/verification_alpha46_first_npc.json`
4. `research/reports/first_npc_runtime_trace_alpha46.json`
5. `research/reports/verification_alpha45_event_pointer_chain.json`
6. `outputs/treasure_hunter_fr/projet_fr.json`
7. `outputs/treasure_hunter_fr/dialog_source_roots.json`
8. `outputs/treasure_hunter_fr/thg_project.py` et `thg_codec.py`
9. `research/scripts/audit_dialogue_pointer_chains_alpha45.py`
10. `research/scripts/triage_candidate_code_targets.py`

*Fin du rapport.*
