# Alpha53 — première passe de traduction des champs Alpha49–52

Date : 20 décembre 2026. Base : Alpha52, commit `3aab18f03fb598b5ac343643c5497af17ba7e72e`. La branche historique et le catalogue Alpha50/51 sont conservés sans modification. Ce lot constitue une **candidature de traduction**, pas une livraison intégralement validée en jeu.

## Vérification de l'Alpha52

- Les ROMs privées EN (4 Mio) et JP (3 Mio) ont les SHA-256 attendus par le codec.
- Les 115 signatures EN et JP ont été vérifiées. Pour les consignes, le rapprochement JP se fait par enregistrement homologue de la table, non par offset du texte EN. Le champ D027C40 partage trois sélecteurs EN dont deux variations JP (03 et 1D), toutes relatives à l'entraînement.
- Le traceur Alpha52 comporte exactement les 35 fenêtres et leurs plages issues de l'Alpha51 ; son fichier passe le contrôle de syntaxe Lua. Cela ne valide pas les API Mesen en cours d'exécution.
- Une anomalie préexistante empêche de compiler le catalogue éditorial fourni tel quel : D2DB3C7, non traduit et anciennement identifié comme faux début LZ, a perdu un espace de fin dans sa métadonnée `english`. Le script restaure uniquement ce caractère dans la nouvelle copie, après contrôle de la signature, de la longueur et des commandes. Il ne rend pas cette fiche traduite ou valide.
- Le moteur respecte toujours les retouches historiques ; aucun champ autre que les 66 sélectionnés n'est traduit par cette passe.

## Premier lot

| Famille | Champs | Brouillons FR | En attente |
|---|---:|---:|---:|
| Consignes de combat | 26 | 26 | 0 |
| Choix événementiels | 15 | 12 | 3 |
| Fenêtres événementielles | 35 | 28 | 7 |
| Événements en consultation | 39 | 0 | 39 |
| Total | 115 | 66 | 49 |

Les choix du code de la grenouille D0F39F2 et D0F3A0B figurent parmi les trois choix non réécrits : les chiffres 1/2/3 sont déjà identiques à la forme EN ; conserver les deux sources et leurs indices distincts. La question narrative et le mécanisme de réponse restent à vérifier. Le choix D0E8AD3 est laissé en attente : l'action négative JP n'est pas clairement visible en EN.

Fenêtres laissées en attente : D082A2B (commande variable JP absente de la version EN), D0F0610 et D0F062C (capacité très courte, formule d'adieu à déterminer), D0FBDF9 (divergence de sens EN/JP), D192E66 et D192F20 (discordances et contexte), D194974 (onomatopée JP contre réaction EN). Ne pas les marquer relues. Les fenêtres courtes déjà remplies restent des brouillons condensés ; certaines nécessiteront une relocalisation si leur français doit être plus explicite.

Les divergences EN/JP sont traitées avec prudence : objectif de combat des rats, Jormungand, restitution, choix de déplacement, apprentissage du soin et dialogue d'Atlantis. Le vocabulaire établi (ACT, GARDE, SP, Giv, Soin, Roi obscur, Jormungand) est conservé. Les valeurs d'état de combat et toutes les commandes EN restent intactes. Les formulations FR reposent sur le sens des textes disponibles, sans prétendre à une relecture native exhaustive.

## Reproduction et utilisation de l'atelier

À la racine du dépôt, avec les deux ROMs privées exactes et Python 3.10+ :

    python -B research/audit53/check_and_build.py work/en.sfc work/jp.sfc work/alpha53

Le dossier de sortie doit être neuf. Le script produit le projet retouchable `projet_fr_alpha53.json` (ouvrir via « Ouvrir un projet » dans l'atelier Alpha51), deux ROMs privées et deux IPS (isolé et complet), ainsi qu'un relevé JSON. Il ne remplace ni le catalogue initial ni un dossier existant. Une option `--project CHEMIN` permet de reprendre une copie de travail compatible ; en présence de retouches différentes sur les champs concernés, le script refusera la fusion au lieu de les écraser.

Toutes les traductions ajoutées sont en statut draft. Le relevé `verification.json` vérifie les limites d'encodage/largeur, les 39 pointeurs de combat, les 12 retours vers FE, les 28 écritures en place, le maintien des 49 sources non réécrites et la reconstruction des IPS. Le build complet conserve les traductions précédemment présentes dans le projet de base.

## Validation restante

Mesen n'est pas disponible dans cet environnement. Aucun test visuel ou trajet naturel n'a été exécuté ; les captures Alpha48 portent sur le texte EN, pas sur ces nouvelles formulations. Les limites de largeur du moteur sont provisoires et ne suffisent pas à prouver la disposition réelle des fenêtres. Priorité : tester les objectifs de combat, les menus de choix (notamment les trois réponses), le tutoriel L/R et Atlantis avec une SRAM/savestate privée vérifiée ; contrôler l'affichage, les indices de choix, les nombres dynamiques et les transitions. Les 39 champs en consultation nécessitent encore un mode d'écriture sûr.

Aucune ROM, SRAM ni sauvegarde n'est ajoutée au Git.
