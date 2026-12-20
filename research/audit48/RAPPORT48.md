# Alpha48 | Annonces de combat dans Mesen

## Résultats

Les 26 sources de combat identifiées dans Alpha47 s'affichent en anglais lorsque le sélecteur reçoit les identifiants correspondants. Les 39 lignes de table représentent 35 identifiants distincts. Chaque identifiant a été testé, avec un témoin supplémentaire sans intervention. Les 36 exécutions ont terminé avec un code de sortie nul. Les lignes répétées pour un même identifiant ne sont pas individuellement validées.

Les captures intégrales font 256 × 239 pixels. planche.png juxtapose les lignes 154 à 211. Inspection visuelle des 27 rendus distincts, témoin compris. Les identifiants partageant une même cible donnent des pixels identiques dans cette zone. Les 26 consignes sont lisibles, sans coupure visible dans cette configuration. Le témoin 0A affiche le texte par défaut à 84:F894. Dans ce cas le pointeur intermédiaire F7C2 n'est pas le pointeur final.

## Portée

Le test utilise la ROM EN exacte avec un état historique de la route Alpha24 avant le combat de la grotte, et non une partie commencée à zéro sur la ROM EN. L'état 52340 est trop tardif, la sélection est déjà faite. Reprise au compteur de route 51930, compteur PPU 51940 au chargement. Maintien de Haut hors dialogue et bouton A périodique en dialogue. Le combat naturel de cette route est 0A.

Au compteur 52248, le script remplace temporairement $7E:1B48 à 84:F7A1, laisse tourner AA:875D, puis restaure 0A à 84:F7A5. Aucune écriture du pointeur texte par le script. À 84:F7BB il relève $18C1–C3 et confirme l'identifiant restauré. Un callback observe la lecture du premier F8 de la cible. Capture à +80, arrêt à +150. Le témoin ne modifie pas la mémoire. Aucune ROM modifiée.

Cette expérience démontre la sélection et le rendu avec les données de la grotte. Les rencontres des autres zones, leur accessibilité, les pénalités effectives et les conditions de victoire restent à vérifier. Les lectures JP sont issues de la table Alpha47. Aucun test de rendu JP ou FR ici. Les 26 sources restent absentes du catalogue. Elles font partie des 113 d'Alpha47, sans ajout au total. Les 87 autres ne sont pas testées par cette passe.

## Variables et écarts de sens

* 3B et 19 affichent Blue et Ponga par F8:0C01 et F8:0C03. Vérifier également les noms personnalisés.
* F8:10 suivi d'un identifiant produit les noms du bestiaire. Correspondances visuelles avec les fiches du catalogue, 26 → B029 Fenril, 3B → B050 Werewolf, 70 → B103 Coctrice, 6F → B102 Evil Bud, 6E → B101 Fossile, 68 → B095 Lady Mary. Les paramètres sont en hexadécimal. Préserver la commande, sans figer le nom dans la phrase.
* 2D et 63 donnent la même consigne sur les rats. Le JP comprend une seconde instruction sur l'illusion à vaincre. F6 affiche Bone Dino pour 世界蛇. Garder ces écarts ouverts jusqu'au contrôle des combats concernés.

## Reproduction

Depuis la racine du dépôt avec Alpha47, Python et Pillow. Contrôle hors émulateur des fichiers fournis par python research/audit48/verify.py. Pour rejouer, utiliser Mesen Windows 2.1.1 et la sauvegarde privée alpha25_cave_junction_east/route.state. Les empreintes de l'état, de la ROM, de l'exécutable et des captures figurent dans les JSON individuels. Le hash du Lua généré dépend des chemins locaux. Les seules sorties temporaires sont dans work/test48. La relance remplace les preuves de cette passe, travailler sur une copie.

    python research/audit48/run.py D:/Mesen/Mesen.exe D:/en.sfc CHEMIN/alpha25_cave_junction_east/route.state
    python research/audit48/verify.py

Pour un contrôle ciblé, ajouter par exemple base 2d 63 f6 après le chemin de sauvegarde. controle.tsv relie les traces et captures aux textes. combats.json est une vue enrichie séparée. Aucun état, exécutable ou fichier ROM dans le commit.
