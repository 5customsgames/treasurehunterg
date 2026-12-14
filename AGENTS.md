# Consignes de travail

Lire `HANDOFF.md`, puis `REPRISE_LLM.md` avant de poursuivre, puis les sources actuelles concernées.
L'objectif reste la traduction française complète de Treasure Hunter G et un
éditeur exploitable, avec catégories distinctes. Il n'est pas atteint.

- La référence distribuée est l'alpha32 dans `outputs/treasure_hunter_fr/`.
  Elle inclut13 commandes d'inventaire,30 conseils de combat supplémentaires et
  deux annonces, le bandeau COMBAT !, trois commandes de combat retouchables,
  dix libellés du panneau de statut et le « PV » de la barre d'action du
  bas. Elle reste incomplète. Lire HANDOFF.md.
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
