# Alpha49 — Atelier de traduction

Ouvrir Lancer_editeur.cmd avec Python 3 et Tk. Les dossiers de travail antérieurs restent utilisables. À l'ouverture d'un projet EN compatible, l'éditeur ajoute en mémoire les 113 fiches issues de l'audit. Enregistrer sous permet de garder une copie distincte. Ne pas rouvrir cette copie enrichie avec un ancien atelier pour la compiler.

* Consignes de combat — 26 textes modifiables. Les identifiants liés partagent la retouche. Deux lignes de 224 px au maximum. Conserver F8:1E et les variables. Les messages qui dépassent leur emplacement utilisent le remplissage FF adjacent disponible ou un emplacement libre de la banque 84 avec mise à jour des références. Le manque de place provoque une erreur.
* Choix événementiels — 13 textes modifiables dont trois à trois réponses. Conserver les séparateurs <F8:00> et l'ordre des réponses. Limite de 96 px par option expérimentale. Le mécanisme de saut conserve le FE et le script suivant.
* Événements à vérifier — 74 sources consultables, notes modifiables. Aucune écriture de ces textes en ROM.

Les nouvelles fiches sont vides en français. Le fichier projet_fr.json suivi dans Git reste inchangé. Les 113 entrées supplémentaires sont dans audit_sources49.json. Les statuts « observé » des consignes désignent le rendu anglais contrôlé d'Alpha48.

Depuis la racine, python -B research/audit49/check.py D:/en.sfc teste Tk masqué, les filtres, la sauvegarde et la réouverture d'une copie temporaire, la préservation des fiches, les commandes, les plafonds et une réinsertion en mémoire limitée à 39 sources de test. Les textes existants sont exclus de ce test. Les 39 pointeurs de combat et 13 retours de choix sont comparés aux octets attendus. Trois consignes relocalisées dans la fixture. Aucune compilation générale. Rendu des modifications et conditions naturelles à vérifier. Les bornes de largeur ne prouvent pas que le texte sera entièrement visible. Le script sources.py régénère les sources depuis Alpha47 et Alpha48.
