# Alpha50 — Choix événementiels et atelier

## Utilisation

Extraire l’archive dans un dossier distinct et lancer Lancer_editeur.cmd avec Python 3 et Tk. Pour reprendre des retouches, utiliser « Ouvrir un projet » avec le projet JSON compatible, puis « Enregistrer sous ». Ne pas remplacer un dossier de travail existant. Les extensions sont chargées en mémoire et enregistrées avec la copie du projet. Les archives de livraison historiques et le catalogue éditorial fourni restent inchangés.

Le filtre Consignes de combat propose 26 champs modifiables liés aux 35 identifiants testés dans Mesen. Le filtre Choix événementiels propose 15 champs modifiables, dont cinq à trois réponses. Événements à vérifier rassemble 74 sources en consultation, avec notes. Les deux choix M031 et M032 déjà connus restent dans Menus. Aucune traduction ajoutée. Les 115 emplacements complètent les 3 745 fiches du projet de référence.

## Vérification des choix

Une recherche depuis FE 3B 01 suivi de 02–07 ou 82–87, avec 0E 81 dans les 128 octets précédents, donne 17 flux aux mêmes bornes EN et JP. Chacun a un en-tête 0D 71 commun aux deux versions et autant de réponses que l’octet de mode masqué par 7F. Le bit haut reste à interpréter. Le test ne démontre pas la couverture des autres formats. Les références 37 sont des correspondances brutes, à confirmer en contexte.

Deux listes purement numériques avaient échappé au filtrage alphabétique. Les appels 37 E9 B9 9E et 37 02 BA 9E aux PC 0F3815 et 0F3835 ciblent les en-têtes 9E:B9E9 et 9E:BA02. Ils suivent la demande de code D0F3807 dans la zone de la grenouille. Les deux listes se terminent par FE 3B 01 03 et une séquence de retour finissant par 38. Les octets 3C 81 01 70 après les appels sont compatibles avec une sélection de branche.

| Source | Anglais | Japonais |
|---|---|---|
| D0F39F2 | 1 / 2 / 3 | ゲ / グ / ケ |
| D0F3A0B | 1 / 2 / 3 | ロ / ケ / ワ |

Les indices sont à préserver. Ne pas fusionner les fiches malgré leur texte anglais identique. Le rendu, les indices renvoyés et les indices narratifs de cette énigme restent à contrôler. Les rapprochements JP proviennent de la ROM et du complément provisoire Alpha47.

## Tests et limites

Depuis la racine du dépôt, exécuter dans une copie avec Python 3, Tk et les deux ROM privées.

    python -B research/audit49/sources.py
    python -B research/audit50/choices.py D:/en.sfc D:/jp.sfc
    python -B research/audit49/check.py D:/en.sfc

Les deux premiers scripts régénèrent les relevés. Le troisième teste l’éditeur masqué et une réinsertion ciblée en mémoire de 41 champs de test, dont trois relocalisations de combat. Vérification des pointeurs, des séparateurs, des commandes, du retour au FE et des octets suivants. Les contrôles portent sur les données et le fonctionnement de l’éditeur. Pas de compilation générale ni de validation Mesen des textes retouchés. La limite provisoire de 96 px par choix ne garantit pas le cadrage de toutes les fenêtres. La banque 84 dispose d’un espace limité. L’export peut refuser des textes trop longs. Pour les preuves du rendu EN des 26 consignes, consulter research/audit48 dans le dépôt.
