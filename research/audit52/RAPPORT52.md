# Alpha52 — Préparer la validation Mesen des fenêtres Alpha51

Cette étape ajoute un traceur Mesen pour les 35 fenêtres rendues modifiables dans Alpha51. Elle ne modifie ni le catalogue de traduction ni la ROM.

## Traceur

Fichier : `research/audit52/trace_alpha51_windows.lua`

Le traceur surveille les plages ROM des 35 fenêtres et enregistre :
- le numéro de frame ;
- l'identifiant de la fenêtre ;
- l'adresse CPU et l'octet lu ;
- le PC au moment de la lecture ;
- le pointeur long du lecteur générique (DP $3E) et Y ;
- une capture PPM environ 45 frames après le premier accès à chaque fenêtre.

Il reprend le principe de chargement d'état employé dans le probe Alpha48. Renseigner `OUT` au début du script. Pour utiliser un fichier SRAM, laisser `STATE = ""` (valeur par défaut), placer le fichier .srm dans le même dossier que la ROM avec exactement le même nom de base, puis lancer cette ROM dans Mesen. Le jeu chargera alors sa SRAM et proposera les emplacements présents. Pour un savestate .mss, renseigner au contraire le chemin dans `STATE`. Les adresses de surveillance sont calculées depuis les offsets LoROM des 35 fenêtres.

## Fichiers de test reçus le 20/12/2026

- SRAM `15 Point of no return.srm` : 8 192 octets, SHA256 `978993634c9865c0377c97e6aa674fcffc6173166ef2166fc052ee2205b64a5c`.
- Archive `Treasure Hunter G (Japan) (T-En by Metalhawk and Obsolete Translations v1.0b2).zip` : contient une image SFC de 4 194 304 octets. Après extraction, sa SHA256 est `aa330a620d0091b82cccd22c2ac7580c8b78edae85a2f7076fafa918e697eb3b`, exactement celle de la base US attendue par le projet. SHA1 `BF23C193159C89DFEE1CABC6C1B81CC3289E6805`. Malgré le nom de l'archive, l'empreinte confirme qu'il s'agit bien de la base US patchée en anglais attendue par l'atelier.
- La SRAM et la ROM sont donc disponibles et compatibles au niveau de l'identité de la ROM. **Le contenu de la sauvegarde et la présence effective d'un emplacement Atlantis restent à confirmer en lançant le jeu dans Mesen.**

**Un accès à une plage ROM n'est pas une preuve d'affichage.** Il faut rapprocher la trace de la capture d'écran et vérifier que le texte est effectivement visible. Le lecteur 80:AE66 est générique et ne doit pas être interprété comme une routine dédiée aux dialogues.

## Groupes à couvrir

- `D02FA6F` : consigne de changement de direction en combat.
- `D082A2B` à `D082A5E` : séquence d'apprentissage de magie / soin.
- `D087395` à `D087A02` : séquence narrative d'Atlantis.
- `D08DB57` à `D08DBD6` : échanges autour de la magie.
- `D09702D`, `D097045` : répliques de fuite / défi.
- `D0F0610`, `D0F062C`, `D0FBB10`, `D0FBDF9`, `D0FBE4F` : événements courts et messages de système.
- `D1928FA` à `D194974` : événements tardifs / répliques courtes.

## État de validation

- Vérification structurelle Alpha51 : 35 fenêtres repérées ; 35 en-têtes EN/JP identiques et 35 terminaisons FF contrôlées.
- Réinsertion en mémoire : 76 champs de test vérifiés par le contrôle Alpha51.
- Validation visuelle Mesen : **à faire**.
- Aucune fenêtre ne doit être marquée `reviewed` sur la seule base d'un hit mémoire.

## Dépendance

Le dépôt ne contient volontairement aucune ROM ni aucun savestate. Le savestate `treasure.mss` précédemment utilisé cible le premier PNJ ; il ne constitue pas un état de test démontré pour les séquences Atlantis, magie ou événements tardifs. Il faut donc fournir des états Mesen situés avant les scènes correspondantes, ou les atteindre manuellement dans une session de jeu. Ne pas prétendre que le rendu Alpha51 est validé tant que les captures correspondantes ne sont pas examinées.
