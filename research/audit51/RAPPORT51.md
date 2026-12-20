# Alpha51 — Fenêtres événementielles

Extraire l’archive dans un dossier distinct et lancer Lancer_editeur.cmd avec Python 3 et Tk. Pour reprendre des retouches, ouvrir le JSON de travail puis utiliser « Enregistrer sous ». Le passage depuis Alpha50 conserve les notes, les statuts et les retouches.

La catégorie « Fenêtres événementielles » rend modifiables 35 sources déjà recensées. Elle comprend des répliques d’Atlantis, des messages d’apprentissage de la magie et un conseil pour changer de direction en combat. Le compteur de l’atelier affiche la capacité en octets. L’écriture se fait dans l’emplacement initial, avec des espaces de remplissage avant FF. Les commandes gardent leur ordre. Le nombre maximal de lignes reprend celui de la source anglaise et le plafond provisoire de largeur est de 216 px par ligne, espaces de remplissage compris.

L’atelier contient 3 860 fiches. Parmi les 115 fiches ajoutées depuis Alpha49, 76 sont modifiables et 39 restent accessibles en consultation. Le catalogue éditorial fourni a la même empreinte qu’avant cette étape.

## Preuves et limites

Le relevé concerne les fenêtres 0E 00 et 0E 01 dont les cinq octets d’en-tête sont identiques en EN et JP, avec le même emplacement du terminateur FF. Les plages ne se superposent pas aux fiches du catalogue initial. Trois fenêtres de cette famille n’ont pas satisfait la condition sur l’en-tête et restent en consultation.

Le contrôle de l’atelier vérifie 76 réinsertions sur une copie en mémoire avec des textes de test. Pour les 35 fenêtres, il compare l’en-tête, le contenu réencodé, le terminateur et les octets suivants. Il vérifie aussi la migration d’une note Alpha50 et le refus des textes qui dépassent la place prévue. Le rendu de ces retouches dans Mesen reste à vérifier. L’espace d’origine peut imposer des formulations courtes.

## Reproduction

Depuis la racine du dépôt avec les ROM privées.

    python -B research/audit51/windows.py D:/en.sfc D:/jp.sfc
    python -B research/audit49/check.py D:/en.sfc
    python -B research/audit51/package.py CHEMIN/Atelier51.zip

Le dernier script ouvre l’atelier depuis le ZIP extrait et vérifie les quatre catégories d’audit. Le ZIP contient les sources de l’outil et le catalogue.
