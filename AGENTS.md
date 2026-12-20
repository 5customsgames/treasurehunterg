# Consignes de travail

Lire `HANDOFF.md`, puis `REPRISE_LLM.md` avant de poursuivre, puis les sources actuelles concernées.
L'objectif reste la traduction française complète de Treasure Hunter G et un
éditeur exploitable, avec catégories distinctes. Il n'est pas atteint.

- La référence distribuée est la 0.58 dans `outputs/treasure_hunter_fr/`.
  Elle reprend intégralement l'alpha54 (dont les 115 champs d'audit Alpha 49–54,
  `N000`/`N001` recâblés, intro et crédits) et ajoute 147 oublis vérifiés
  (3 consignes `F8:1E` hors table, `D09E0FE` du prêtre, 12 cartes du générique
  de fin `D05D4FD`–`D05D70F`, 131 lignes `0F`/`10`/`0E81`). Elle reste incomplète
  et non vérifiée dans Mesen pour Alpha 54/55. Lire `research/audit_0.58/RAPPORT_0.58.md`.
  Les prototypes alpha25/26 et DMA à descripteurs en banque FF sont invalidés.
- Utiliser le japonais pour vérifier le sens ; l'anglais est la base technique.
- Conserver CONTINUE, NOUVEAU JEU, leur police harmonisée, et les crédits
  « Traduction Française » / « 5CUSTOMS » dans la petite police originale. Aucun logo.
- Ne pas committer de ROM, SRAM, savestate, émulateur ou fichiers temporaires.
- Ne pas confondre quantité de brouillons et couverture du jeu complet.
- Exécuter les scripts depuis la racine du dépôt. `work/` est local et ignoré.
- Documenter exactement la portée des tests et toute régression observée.
- Ne pas lancer aveuglément les anciens scripts de migration, traduction,
  empaquetage ou checkpoint : certains modifient des fichiers et ne sont pas idempotents.
- Conserver l'historique Git ; aucun push forcé n'est nécessaire.

Le guide de reprise et les preuves actuelles priment sur les anciens checkpoints
qui contiennent des hypothèses désormais invalidées.
