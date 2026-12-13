# Consignes de travail

Lire `HANDOFF.md` avant de poursuivre, puis les sources actuelles concernées.
L'objectif reste la traduction française complète de Treasure Hunter G et un
éditeur exploitable, avec catégories distinctes. Il n'est pas atteint.

- La référence distribuée est l'alpha27 dans `outputs/treasure_hunter_fr/`.
  Elle ajoute 13 commandes d'inventaire retouchables et reste une alpha incomplète.
  Lire HANDOFF.md pour les preuves et les prochaines actions. Les prototypes
  alpha25/26 et DMA à descripteurs en banque FF sont invalidés.
- Les sources courantes intègrent un candidat alpha28 avec30 conseils de combat
  supplémentaires. Son état et les contrôles restants sont dans HANDOFF.md.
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
