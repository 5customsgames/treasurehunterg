# Consignes de travail

Lire `HANDOFF.md` avant de poursuivre, puis les sources actuelles concernées.
L'objectif reste la traduction française complète de Treasure Hunter G et un
éditeur exploitable, avec catégories distinctes. Il n'est pas atteint.

- La référence distribuée est l'alpha24 dans `outputs/treasure_hunter_fr/`.
- Le prototype alpha25 à8192 octets est rejeté en combat. Le nouvel essai alpha26
  contextuel4K fonctionne sur les cas testés mais reste non livrable : restauration
  complète, allocations et intégration à l’éditeur sont encore à faire.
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
