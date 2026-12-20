# Alpha52 — Contrôle statique de la SRAM Atlantis

Date : 20 décembre 2026.

## Fichiers fournis et empreintes

- ROM extraite de l'archive fournie : 4 194 304 octets.
- SHA256 ROM : `aa330a620d0091b82cccd22c2ac7580c8b78edae85a2f7076fafa918e697eb3b`.
- SHA1 ROM : `BF23C193159C89DFEE1CABC6C1B81CC3289E6805`.
- Cette empreinte correspond à la base US anglaise attendue par le projet (malgré le nom de l'archive qui contient « Japan »).
- SRAM `15 Point of no return.srm` : 8 192 octets.
- SHA256 SRAM : `978993634c9865c0377c97e6aa674fcffc6173166ef2166fc052ee2205b64a5c`.

## Inspection de la SRAM

Trois blocs de 0x800 octets situés aux offsets 0x0800, 0x1000 et 0x1800 contiennent chacun des données non nulles et présentent des en-têtes différents. Cela indique trois blocs de sauvegarde candidats ; ce contrôle statique ne prouve pas encore que les trois soient des emplacements valides sélectionnables dans le jeu.

| Bloc | Offset | Octets non nuls | SHA256 |
|---|---:|---:|---|
| A | 0x0800 | 1049 | `14b548a125ffbf704f06ae7dfcba8fe92d7d4b24b085482d4a76ed1f456837c6` |
| B | 0x1000 | 1040 | `da9f7ce7c06c6f21335bea2ca79c13568b2b52aea2c8a1474b406670d94afe4a` |
| C | 0x1800 | 1050 | `be95da49dbe4c7b53dd3f33e615320798fed6582b8e637f6df9339da3a338184` |

Les en-têtes et les premiers octets des trois blocs diffèrent. Aucune correspondance fiable entre ces valeurs et l'index 21 (« Atlantis / Island ») de la table des libellés de sauvegarde n'a encore été démontrée. Ne pas attribuer arbitrairement Atlantis à un bloc.

## Préparation de l'essai Mesen

L'archive de test `Alpha52_test_Atlantis_Mesen.zip` contient :
- la ROM extraite ;
- une copie de la SRAM nommée avec la même base que la ROM, pour le chargement automatique du sidecar ;
- `trace_alpha51_windows.lua`, qui surveille les 35 fenêtres Alpha51 et produit un journal TSV et des captures PPM après les premiers accès.

## État et limites

- Identité de la ROM : confirmée par SHA256/SHA1.
- Taille et structure de la SRAM : contrôlées.
- Trois blocs de données candidats : repérés.
- Atlantis sélectionné en jeu : non confirmé.
- Exécution Mesen et rendu réel des 35 fenêtres : non exécutés dans cet environnement (Mesen n'est pas installé).
- Un accès mémoire au texte n'est pas à lui seul une preuve de rendu ; examiner les captures associées.

Prochaine action : ouvrir la ROM dans Mesen avec la SRAM sidecar, repérer le bloc dont l'écran de chargement affiche Atlantis, charger cette partie puis exécuter le traceur pendant les scènes. Préserver le fichier SRAM original ; travailler uniquement sur la copie de l'archive de test.
