# Treasure Hunter G — traduction française 5CUSTOMS

Projet de traduction SNES / Super Famicom en cours, accompagné d'un éditeur Python.
Le jeu n'est **pas encore entièrement traduit ni validé**.

- [État actuel et pièges](HANDOFF.md)
- [Rapport global du projet et cahier des charges d'audit ROM (20/12/2026)](RAPPORT_GLOBAL_PROJET_ET_AUDIT_ROM_2026-12-20.md)
- [Procédure précise pour un autre LLM](REPRISE_LLM.md)
- [Atelier alpha57, dernière version distribuée](outputs/treasure_hunter_fr/Atelier_Treasure_Hunter_FR_alpha57.zip)
- [Rapport Alpha 57 (polish + enquête bannières)](research/audit57/RAPPORT57.md)
- [Rapport Alpha 56 (4 oublis EN + 3 bugs JP bruts corrigés)](research/audit56/RAPPORT56.md)
- [Rapport Alpha 55 (147 oublis vérifiés)](research/audit55/RAPPORT55.md)
- [Rapport Alpha 54 (115 champs d'audit)](research/audit54/RAPPORT54.md)
- [Mode d'emploi](outputs/treasure_hunter_fr/LIRE_MOI.txt)
- [Projet français retouchable](outputs/treasure_hunter_fr/projet_fr.json)

L'éditeur distingue dialogues, tutoriels, objets, équipements, objets clés,
bestiaire, compétences, messages de combat, menus, lieux et HUD / panneau de
statut. Les textes restent majoritairement des brouillons à relire en contexte.

## Utilisation

Python 3.10+ avec tkinter ; aucune bibliothèque tierce pour l'atelier.
Décompresser l'archive puis lancer `Lancer_editeur.cmd`, ou exécuter :

```powershell
python outputs/treasure_hunter_fr/thg_editor.py
```

La base technique est la version anglaise v1.0b2 Metalhawk / Obsolete Translations.
La ROM japonaise sert de référence éditoriale. Aucune ROM n'est distribuée.

SHA-256 de la ROM anglaise sans en-tête :
`aa330a620d0091b82cccd22c2ac7580c8b78edae85a2f7076fafa918e697eb3b`

La valeur exacte de référence, contrôlée par le chargeur, est dans
`outputs/treasure_hunter_fr/inventaire_roms.json` et `thg_codec.py`.

## Sources et recherches

`outputs/treasure_hunter_fr/` contient l'atelier, les données, IPS, aperçus et rapports.
`research/` conserve une copie des scripts, catalogues historiques et notes issus
du travail local. Ces scripts sont de la recherche : certains essais sont invalides
ou dangereux à réexécuter sans lecture préalable. Voir `research/SNAPSHOT.json`.

`work/` reste ignoré : ROMs personnelles, émulateur, savestates, captures intermédiaires
et diagnostics. Sur la machine d'origine, c'est une jonction vers l'ancien dossier
de recherche. Les tests natifs nécessitent ces ressources locales ; ils ne sont pas
entièrement exécutables sur un clone vierge sans reconstruire leurs préconditions.

Les archives alpha20 à alpha31 sont conservées comme livraisons historiques.
Les recherches alpha25 ne sont pas une livraison : l'extension globale de police
fonctionne dans certains menus mais corrompt l'affichage en combat.

L’alpha27 ajoute treize commandes d’inventaire retouchables, avec police française
et restauration testées dans le monde et en combat. Le ZIP extrait reconstruit
le patch à l’octet près. Les versions alpha25/26 sont des recherches non distribuées.

L’alpha28 ajoute30 conseils de combat dans Tutoriels et deux annonces dans
Messages de combat, avec nombre dynamique et centrage. Les textes restent des
brouillons ; leurs déclencheurs et le jeu complet ne sont pas tous validés.

L’alpha29 ajoute le bandeau COMBAT ! retouchable, avec police bitmap française
embarquée. Le paquet extrait reconstruit exactement le patch distribué.

L’alpha30 ajoute ALLIÉS, EXAMINER et FIN TOUR dans Menus. Les variantes de
police d’inventaire conservent ces commandes après fermeture. Les 69 contrôles
dédiés couvrent le premier combat et certains menus ; le jeu reste incomplet.

L’alpha31 ajoute dix libellés du panneau de statut (NIV, PV, SP, ATTAQUE,
VITESSE, GARDE AV, CRITIQUE, GARDE AR, ESQUIVE, FAIBLE) dans la catégorie
HUD / panneau de statut. La sémantique est validée sur le japonais (SP =
pouvoir spécial propre au jeu ; FAIBLE pour 弱点 ; GARDE AV/GARDE AR pour
Fガード/Bガード) et harmonisée dans les tutoriels et graines associées.
La ROM `8b50ac64…` est prouvée naturellement à la frame 53500 (0 échec) et
vider ces champs reconstruit alpha30 à l'octet près. Glossaire :
`outputs/treasure_hunter_fr/GLOSSAIRE.md`.

L’alpha32 repasse la barre d’action du bas en « PV » : copies de tuiles
natives P/V en banque0 uniquement (la police du panneau n’y sert pas),
tilemap intacte, « ACT » inchangé. La ROM livrée `d1178b68…` diffère du
candidat prouvé nativement `c8a52327…` de 4 octets (champ checksum SNES
recalculé par le pipeline) : « PV 62/62 » à la frame 53500 et barre de
portraits à la frame 52900 lui sont donc transposables. Drapeau projet
`bottom_bar_pv` : désactivé, il reconstruit alpha31 à l’octet près (champs
HUD présents) ou alpha30 (champs vidés).

Le candidat alpha33 (non empaqueté) rétablit les deux-points de ATTAQUE:,
GARDE AV: et GARDE AR: dans les deux derniers pixels de la dernière tuile,
sans nouvelle cellule de carte. La ROM `3c09c0ec…` est prouvée nativement à
la frame 53500 (31/31 tuiles, 0 échec) ; retirer les trois deux-points
reconstruit alpha32 `d1178b68…` à l’octet près. Alpha32 reste la version
distribuée ; voir `research/reports/hud_colons33.json`.
