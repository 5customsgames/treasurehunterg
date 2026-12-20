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

Il reprend le principe de chargement d'état employé dans le probe Alpha48. Renseigner les chemins `STATE` et `OUT` au début du script avant de le lancer dans Mesen. Utiliser une ROM compatible avec le savestate. Les adresses de surveillance sont calculées depuis les offsets LoROM des 35 fenêtres.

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
