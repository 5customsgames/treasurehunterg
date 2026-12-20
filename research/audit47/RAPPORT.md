# Treasure Hunter G | Rapport général Alpha47

Complément au rapport global du 20 décembre 2026. Base alpha46-first-npc-runtime-trace, commit 217a862ea1dae169f3ff0fd2b3cba0c90a339dcc. Copie isolée. Aucun changement de catalogue, de traduction, de patch ou de ROM. Aucune construction.

## Verdict

113 emplacements EN à caractère textuel confirmé statiquement manquent dans les plages du catalogue. Ils donnent 104 chaînes anglaises distinctes après retrait des espaces périphériques. Il reste à établir leur utilisation réelle. Les 26 consignes de combat ont le meilleur lien avec un consommateur. Les 87 autres flux sont identifiés par structure, lecture parallèle et contexte. Leur premier octet utile, leur indépendance et leurs conditions doivent encore être vérifiés. Ce bilan inclut des pistes déjà citées avant Alpha47, notamment la vente. Il ne compte pas 113 nouvelles scènes.

Le catalogue compte 2 912 entrées et 833 champs annexes, soit 3 745 fiches pour 3 631 offsets distincts, auxquels s'ajoutent les blocs intro et crédits. Les 2 880 offsets du manifeste sont représentés. Le relevé complémentaire comporte 2 224 positions, dont 17 déjà indexées. La jointure se fait par offset EN, jamais par ressemblance du texte. Il y a 5 838 positions dans l'union, y compris les ressources et les lectures invalides. Ces positions ne constituent pas un nombre de dialogues.

| Classe | Ensemble complémentaire | Hors catalogue |
|---|---:|---:|
| Confirmé |113|113|
| Probable |173|160|
| Faux début |747|746|
| Non résolu |1191|1188|

Les 13 probables déjà indexés viennent du relevé EN seul Alpha44. Les trois non résolus indexés sont D061AB6, D1A53BA et D1B538C. Le dernier recoupement est D2DB3C7. Aucun rejet ne supprime une fiche. Les statuts de catalogue.json sont hérités ou indicatifs, la décision sur les recoupements se lit dans inventaire.json.

## Découvertes par famille

* Combat, 26 cibles. PC 0277D0 à 027892 inclus, 39 enregistrements de cinq octets, zéro terminal à 027893. L'ID occupe +0, le couple auxiliaire +1/+2 et le pointeur court +3/+4. La banque effective est 84. Les IDs 50, 7A et BB se répètent. Le premier enregistrement correspondant suffit dans la voie texte. Les répétitions ne multiplient pas les racines.
* Événements 0E 00, 22 flux. Tutoriel LR à 02FA6F, acquisition de soin à 082A5E, séquence d'Atlantis à 0878A1–087A02, magie à 08DB57–08DBD6. Les 16 flux 0E 01 comprennent 0FBB10, 0FBDF9 et 0FBE4F. Plusieurs semblent continuer une fenêtre antérieure.
* Choix, 13 flux 0E 81 avec séparateurs F8:00. Sauvegarde et SP à 09E0A2, montants à 0A2AB1, achat et vente à 19169C. Le Oui/Non de 09ED18 a des homonymes dans M031 et M032, mais sa source physique est différente. Ne pas inverser les indices de réponse.
* F0 00 00, 17 flux dont auberge, inspection du journal et du pantalon, gains, inventaire plein. Ce préfixe est une signature locale. Son interprétation complète comme instruction reste ouverte.
* Autres, 19 flux. Douze après 10, trois après 0F, deux après 00 00, un après 01 00 et un commençant par F8 02. La question de vente à 01514B appartient à un flux qui commence à 015147 par F8 02 00 0C dans les deux ROM. Les sauvegardes 0FBC4A et 1909A3 partagent le même JP. La défaite à 150D52 utilise F8:0C00. Les acquisitions 1B7449, 1B747A et 1B74AA utilisent F8:18.
* Les fragments du prêtre à 09E076 et du don à 09E0FC/09E0FE restent à examiner. La question de D09E046 est déjà complète en FR. Éviter de doubler sa fin. Trois autres annonces F8:1E à 02793F, 02796C et 027979 sont hors de la table trouvée. Leur JP au même PC n'est pas une correspondance prouvée.

## Sens japonais et corrections

Les 26 cibles de combat sont appariées par enregistrement, les autres par même emplacement et même fin, hypothèse plus faible. Les octets JP et EN restent disponibles. Les exemples ci-dessous décrivent les écarts et ne constituent pas des traductions à intégrer.

* 0279B0 → JP 0278A3, combats 2D et 63. L'anglais n'indique que les rats à épargner. Le japonais précise aussi la cible, l'illusion de l'ascète. 027CB0 → JP 0279D2 oppose Bone Dino à 世界蛇.
* 0B3988. La plaisanterie anglaise sur la discipline s'écarte de l'explication japonaise sur la méthode brutale destinée à faire surgir le pouvoir du personnage. 0A403C oppose deux décisions relatives à une restitution. 0A6B9A demande une relecture des deux réactions.
* corrections.json reprend quatre écarts Alpha41 encore visibles. D05E425 contient 愛 alors que le français parle de la jambe. D1AF951 et D1AF9AC expriment l'attente de quelqu'un en japonais. D029BA2 contient un rire. Deux contrôles techniques supplémentaires concernent le prêtre et la compression. Le premier PNJ D0A20BD et D0A20D2 reste intact.
* glyphes.json fournit 62 hypothèses de lecture supplémentaires, soit 1 452 occurrences de marqueurs remplacées dans une vue séparée. Le bitmap du code k démarre à 109F00 + 22 × (k − 1), onze mots little endian, bit 15 à gauche. Contrôler visuellement avant adoption. Les autres codes restent explicites. Aucune relecture exhaustive du sens des 3 745 fiches.

## Cartographie des lecteurs et des tables

Trois voies de présentation sont distinguées fonctionnellement. Le nombre de moteurs indépendants reste indéterminé.

1. Flux à glyphes, commandes et dictionnaires. La routine 84:E843 double l'index, appelle 84:FF46, lit le mot à 84:E850, puis copie depuis [$3E],Y à 84:E867 vers [$3B],Y à 84:E86D, destination 7E:F7C0 jusqu'au FF. Les PC E852 et E869 signalés lors de callbacks Alpha46 suivent les instructions de lecture. E1:9312 est dans la ROM et non en WRAM. Le lecteur de commandes F8 dépend des longueurs à 0264C8. Les 3 757 entrées extraites avec thg_tool et leurs emplois figurent dans dictionnaires.json. Les emplois issus de candidats restent hypothétiques.
2. Sélection des annonces. 84:F78C prépare 84:F7C0 et appelle 84:E30D. Avec A=1 il appelle AA:875D, qui fixe DBR à 84, compare $1B48, avance de cinq octets en cas d'échec et écrit $18C1–C2 sur succès. Retour C=1 en absence de sélection, d'où repli sur 84:F894. Le code fixe $18C3 à 84 et $18CA à 08, puis rappelle 84:E30D. Cette voie partage le rendu. Le zéro hit du prologue n'invalide pas ces appels statiques. Voir 65816.txt, offsets fichier en première colonne, branches exprimées en PC fichier.
3. Interfaces par tuiles. Les pages DF:8020, DF:89BE et la carte DF:9BB2, les variantes DMA d'inventaire, les libellés de lieux, les crédits et le titre sont documentés par l'atelier. Le traitement LZ est générique. Il ne constitue pas un moteur de dialogue. Les polices et cartes n'ont pas toutes été reconstruites ou lues visuellement dans cette passe.

19 tables ciblées dans tables.json, dont 15 EN, FD JP, verbes d'inventaire, annonces et AD90. Les deux dernières colonnes des lignes combat donnent les PC EN/JP. Les verbes sont relevés comme mots bruts en banque 82. descripteurs.json expose les 102 signatures AD90 et les cibles, y compris le tableau manuel. Le filtre large donne 45 séries non vides et 676 enregistrements possibles, y compris des séries d'un seul élément. Il ne reproduit pas le filtre strict des 587 enregistrements Alpha45. Chaque ligne donne PC, mot court, cible longue et coïncidences de mot court avec un marqueur. La banque du mot court n'est pas démontrée.

series.json donne langue, largeur en octets, PC de départ, nombre, première et dernière cibles. Balayage à chaque alignement, au moins six pointeurs strictement croissants dans une même banque cible, écart maximal 1024, hypothèse locale pour 16 bits et FastROM pour 24. EN 486 et 36 séries, JP 479 et 32. Ce sont des pistes pouvant se chevaucher. Les alias, tables non triées, pointeurs relatifs ou miroirs peuvent échapper à ce filtre. Pour 14 des 113 flux, une adresse longue du début ou de l'un des deux octets précédents apparaît ailleurs. Ce ne sont pas des appels prouvés.

## Compression et preuve Mesen

1 048 flux par ROM passent la décompression bornée depuis les tables croissantes en tête de banque, avec au moins 32 octets de sortie. Les résultats incluent des candidats à confirmer. Parmi les 144 pistes Alpha46 hors catalogue, 99 sont contenues dans ces flux. Pour 58, le découpage brut traverse un changement de paquet et le flux finit exactement au pointeur suivant. Restent 86 ouverts dans ce groupe, dont 41 à l'intérieur de flux. Le script ne tranche jamais sur la seule égalité des octets.

Les 747 faux débuts comprennent 740 franchissements de paquets documentés, six rejets antérieurs étayés et le cas Mesen. Ce classement réfute la lecture linéaire proposée dans le contexte identifié. Il n'exclut ni une seconde utilisation des octets ni du texte dans leur résultat décompressé. D16C196 et D1CD111 traversent des paquets. Pour D1EDD8E, le JMP à 91:DC46 aboutit à PC 08DD8E, différent de PC 1EDD8E. La piste est dans un paquet littéral à 1EDD87 du flux 1ED3C4. Elle reste ouverte.

Mesen Windows 2.1.1, SHA-256 d2eb03c2590c648bf329f127ebcfefd70130e7690a9e2ccdba8616faea1fe96b, retour 0, 1 800 frames EN. trace.txt contient les lignes A47. Le pointeur DB:800C vise DB:AE1F, 3 475 octets vers 5 120 octets à 7E:2000. Le paquet DB:B3C3 est un littéral de cinq octets incluant le prétendu 0F. DB:B3C9 porte une recopie puis DB:B3CB un autre littéral. Les 36 octets à 7E:2897–28BA correspondent exactement au décodeur Python. Les lectures à 80:AE64 sont suivies des écritures à 80:AE66. Aucun passage à E869 dans ce test. Les frames peuvent varier. Ce contrôle ne montre aucun des 113 flux à l'écran.

## Reproduction et suite

Depuis la racine du clone, Python 3.15 testé, sans option -O. Le script vérifie les empreintes des deux ROM et compare la trace conservée. Il réécrit uniquement les résultats de cet audit. Les TSV sont à ouvrir en texte UTF-8, les adresses en hexadécimal. Les fichiers JSON font autorité. Les lignes de catalogue.json et inventaire.json se complètent. absents.tsv, probables.tsv, faux.tsv et ouverts.tsv sont les quatre vues de l'inventaire complémentaire.

    python -B research/audit47/audit.py D:/en.sfc D:/jp.sfc

Pour répéter le contrôle natif, travailler dans work avec une copie privée en.sfc et probe.lua, sans SRAM. Conserver les lignes A47 et vérifier la fin et le code retour.

    D:/Mesen/Mesen.exe --testRunner --enableStdout --snes.port1.type=SnesController --timeout=30 probe.lua en.sfc

banques.json recense les 128 banques EN et 96 JP, empreintes et écarts. Les champs cat et pistes_EN sont des repères EN, y compris sur les lignes JP. Le balayage physique couvre les 7 Mio. Aucune banque n'est certifiée complète sur le plan sémantique. Les banques E0–FF sont propres à l'expansion anglaise. Les motifs de recherche et le filtre bilingue ne capturent pas toutes les longueurs divergentes, les chaînes purement numériques, les commandes opaques ou les ressources d'un autre format. Les pistes identiques retenues et les historiques sont conservés. Le relevé ne contient pas tous les décodages possibles à chaque octet.

Priorités Mesen par scénario, avec sauvegardes privées juste avant le déclencheur. Observer $1B48, AA:875D, $18C1–C3 et le rendu pour 2D, 63 et F6. Tester ensuite 19169C, les trois branches du prêtre, les deux sauvegardes et CONTINUE. Relever les variables des acquisitions et le statut avant et après le choix. Pour Atlantis, vérifier l'ordre des fenêtres, puis le dernier fragment. Pour les trois pistes Alpha45, établir la banque avec le consommateur réel. Archiver une capture et les données de rendu synchronisées à chaque étape. Les 113 flux et les 160 probables hors catalogue attendent ce contrôle. Restent notamment les événements conditionnels, les autres formats de compression, les textes assemblés en RAM, les graphismes hors atelier et le parcours complet. Aucun pourcentage de couverture du jeu n'est défendable.

