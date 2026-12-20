# Alpha54 — 115 champs d'audit traités et compilation complète

Base Git : Alpha53 `8089a4faecba870cd5401f5b481506eb77d1a04f`. Date : 20 décembre 2026.

L'Alpha54 complète **les 49 champs restants du lot Alpha49–53**, sans annoncer que tout le jeu est traduit. Les 66 brouillons Alpha53 et toutes les retouches historiques sont préservés.

| Famille | Champs | Écritures FR | Chiffres inchangés |
|---|---:|---:|---:|
| Consignes de combat | 26 | 26 | 0 |
| Choix événementiels | 15 | 13 | 2 |
| Fenêtres événementielles | 74 | 74 | 0 |
| Total | 115 | 113 | 2 |

Les deux choix numériques de la grenouille sont renseignés dans le projet mais le compilateur ne réécrit pas leur texte ni leur sélecteur. Les trois réponses correspondent aux mêmes indices qu'avant. Le choix D0E8AD3 a été résolu grâce au dialogue précédent : il s'agit de crier encore la formule d'ouverture, ou de ne pas la répéter.

## Nouveaux supports techniques

Les 39 anciennes fiches en consultation sont maintenant éditables avec écriture bornée. Le manifeste `audit_windows54.json` fixe pour chaque champ cinq octets avant le texte, la longueur et le terminateur FE/FF suivi de trois octets. Les signatures EN/JP, le découpage des deux sources et l'absence de chevauchement avec les autres fiches sont contrôlés. D05DC98 a un octet d'en-tête différent dans les deux ROMs ; la divergence est documentée et non assimilée à une identité de script. Aucun pointeur de ces 39 fenêtres n'est relocalisé.

Les fenêtres D029426 et D02945E sont des dispositions à espacements fixes. On préserve leurs espaces, positions et références dictionnaire distinctes ; seul le groupe littéral Huh? devient Heu?, et le décodeur de la ROM compilée vérifie la chaîne. Leurs retouches arbitraires sont refusées : ne pas leur appliquer un réencodage linéaire qui détruirait la disposition.

Les petites capacités imposent des brouillons condensés. D082A2B conserve les commandes EN (la variable présente uniquement en JP n'est pas ajoutée sans trace) ; les répliques brèves et les échos à des fenêtres parentes restent à relire dans leur contexte. Les textes supplémentaires ont tous le statut draft, y compris les chiffres renseignés pour garder un catalogue complet.

## Tests réussis

- 115 fiches validées par l'encodeur et les plafonds de largeur, 113 réinsertions et deux sources numériques inchangées.
- 257 contrôles négatifs réussis : débordements, commandes retirées, chiffres déplacés, modification des dispositions et altérations des en-têtes/terminateurs.
- 39 alias de consignes, 13 sauts de choix et retours FE, 74 fenêtres avec en-têtes et terminateurs préservés.
- Compilations indépendante (113 retouches supplémentaires) et complète (3 839 champs renseignés pris en charge par le build) réussies.
- ROM complète de 4 194 304 octets, SHA256 `c5116399eab427e3f06f052a89c454d612b1ebd88ea4079e087f2e29bd289ae0`. Champ checksum en-tête calculé par le pipeline : 8518. IPS complet de 366 965 octets, SHA256 `d61334842dc13421d9af07a6c3ca2a7334c5a18b245153eada80239abb8c6672`, réapplication identique octet pour octet.
- Le contrôleur réel de l'éditeur a ouvert le projet Alpha54, affiché les 26/15/74 champs par filtre, validé les 115 textes, modifié une réplique, sauvegardé, rouvert, restauré puis exporté la ROM. L'export est identique à la compilation complète. Sur cette machine sans serveur graphique, seuls les widgets Tk ont été simulés ; les méthodes de l'éditeur, la lecture/écriture des fichiers, le compilateur et l'export n'ont pas été simulés.
- Mesen non disponible : **aucun rendu ni déclencheur naturel vérifié**. La validation binaire ne certifie pas la jouabilité, les fenêtres visuelles ou l'ergonomie complète de Tk.

## Utilisation

Le projet distribué dans l'atelier Alpha54 contient les 115 champs renseignés. Décompresser dans un nouveau dossier, lancer `Lancer_editeur.cmd`, choisir la ROM anglaise exacte puis utiliser « ROM française US » ou « IPS US → FR ». La version japonaise exacte sert de référence éditoriale et de base optionnelle de l'IPS JP → FR. Ne pas écraser un ancien dossier de travail.

Reproduction depuis la racine du Git, avec Python 3.10+ et les ROMs privées :

    python -B research/audit54/windows.py work/en.sfc work/jp.sfc
    python -B research/audit54/check_and_build.py work/en.sfc work/jp.sfc work/alpha54
    python -B research/audit54/check_editor.py work/en.sfc work/alpha54
    python -B research/audit54/check_guards.py work/en.sfc

Un projet antérieur peut être fourni à check_and_build.py avec `--project CHEMIN`. Les retouches divergentes sont refusées au lieu d'être écrasées. L'outil corrige seulement la métadonnée D2DB3C7 déjà documentée dans l'Alpha53 si nécessaire. Les sorties privées sont sous work/ et le dossier doit être neuf. Les scripts de test historiques des Alpha49–53 sont à exécuter sur leurs branches respectives ; ils ne décrivent pas la nouvelle répartition des champs.

Aucune ROM ni sauvegarde n'est incluse dans l'atelier ou publiée sur Git.
