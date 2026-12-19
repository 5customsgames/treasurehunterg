# Glossaire — Treasure Hunter G FR

Terminologie validée pour la traduction française. Méthode : le japonais sert à
vérifier le sens, l'anglais v1.0b2 Metalhawk est la base technique seulement.
Chaque entrée indique sa source et son état (voir « Démontré / supposé / non
testé » en bas). Ce glossaire accompagne `thg_hud_status.py`,
`thg_bottom_bar.py` et `projet_fr.json` ; il ne certifie pas la relecture en
contexte du jeu complet.

## Panneau de statut (HUD) — libellés H000..H009

Règles d'écriture : mots entiers, capitales sans accents (police 8 px),
largeur maximale = nombre de colonnes × 8 px. Les deux-points sont retirés
dans alpha32 ; le candidat alpha33 les rétablit uniquement sur H003, H005 et
H007 (voir la note deux-points ci-dessous).

| Clé | Anglais | Français | Japonais | Largeur | Notes |
|---|---|---|---|---|---|
| H000 | LV | NIV | LV | 16 px (2 colonnes) | Niveau. |
| H001 | HP | PV | HP | 8 px | Points de vie. |
| H002 | SP | SP | SP | 8 px (tuile `0x13B`) | **Pas « PM »** : SP est la ressource propre au jeu (pouvoir spécial, augmenté à l'église, restauré par les potions SP, dépensé en combat), comme le HUD japonais. Les dialogues français gardent SP. |
| H003 | ATTACK | ATTAQUE: | アタック | 32 px (mesuré 28) | Candidat alpha33 : deux-points rétablis (3 px avant le mot suivant). |
| H004 | SPEED | VITESSE | すばやさ | 32 px | |
| H005 | FGUARD | GARDE AV: | Fガード | 32 px | Fガード = défense de face. Candidat alpha33 : deux-points rétablis (espace de 2 px). |
| H006 | CRITICAL | CRITIQUE | つうれつ | 32 px | L'ancien deux-points de la colonne 13 est effacé. |
| H007 | BGUARD | GARDE AR: | Bガード | 32 px | Bガード = défense du dos et des côtés. Candidat alpha33 : deux-points rétablis (espace de 2 px). |
| H008 | EVADE | ESQUIVE | かいひ | 32 px | |
| H009 | ELMT | FAIBLE | 弱点 | 24 px (mesuré 21) | **Pas « ELEM »** : 弱点 = faiblesse ; la ligne montre les quatre types 火/氷/雷/物. Accent impossible en 8 px. |

`ACT` et `EXP` restent inchangés (déjà corrects dans la base).

## Termes dérivés harmonisés

- **GARDE AV / GARDE AR** : traduisent Fガード / Bガード partout — HUD,
  tutoriels et graines associées :
  - D02FC69 (conseil de garde), D02FCBE (attaque par-derrière),
    D0A2E8B (statistiques : « DEF av./DEF ar. » remplacé par GARDE AV/GARDE AR) ;
  - D0A4185/D0A41C0 (tutoriel des contrôles : L et R changent le sens de garde) ;
  - I095/I099 (graines de garde directionnelle : « GARDE AV +1 »,
    « GARDE AR +1 » dans description et battle_use).
- **SP** : conservé tel quel dans les dialogues et tutoriels, comme le japonais.
- **FAIBLE** : pour 弱点 ; ne pas réutiliser « ELEM » (anglicisme vague).

## Noms propres — Red, Blue, Rain, Ponga (décision)

**Décision : conserver les noms propres dynamiques.** Red et Blue restent
« Red » et « Blue » ; ils ne deviennent pas « Rouge » et « Bleu ».

- Le japonais écrit レッド / ブルー / レイン / ポンガ dans la table de noms par
  défaut (`0x190DB`, `0x190DF`, `0x190E3`, `0x190E7`) : ce sont des noms propres
  en katakana, pas des adjectifs de couleur à traduire.
- La base anglaise v1.0b2 remplace cette table en `0x1FB1A` (`Red`), `0x1FB1F`
  (`Blue`) et `0x1FB24` (`Ponga`).
- Le moteur copie les noms par `F8:0C00`..`F8:0C03` ; 131 brouillons français
  les utilisent déjà (34 / 42 / 36 / 19). Aucune retouche de ces dialogues
  n'est donc nécessaire.
- Les seules occurrences françaises de « rouge » sont l'épithète de l'ennemi
  J-Elf (`D18FCEB`, `D18FD59`), pas le nom du héros.
- Conséquence : aucun changement de ROM pour cette décision. Les noms
  personnalisés restent écrits par le moteur.
- Non testé : affichage natif d'un nom personnalisé de 5 caractères dans toutes
  les fenêtres ; la référence Blue de `D0296A8` reste absente du cadre anglais
  (problème distinct, non réintroduit sans preuve native).
- Preuves : `research/reports/naming_policy33.json`,
  `research/scripts/audit_red_blue_policy.py` (0 échec).

## Ressources graphiques associées (démontré)

- SP : tuile page0 libre `0x13B` ; FAIBLE : tuiles libres `0x19E/0x19F/0x1B0`.
- Tuile deux-points `0x148` et chiffres `0x50..0x59` : intactes, partagées.
- Mots de carte écrits avec le bit `0x2000` ; page1 `DF89BE` non touchée
  (copie de police d'inventaire en banque3F identique).
- Carte compressée : 1561/1585 octets — 24 octets de marge ; toute retouche
  doit repasser la vérification de capacité.

## Barre d'action du bas — « PV » (alpha32)

La barre d'action du bas (nom + PV/ACT + valeurs + anneaux colorés) conserve
la police épaisse d'origine ; seul le libellé « HP » est remplacé par « PV »
(barre d'exploration et barre de portraits). « ACT » reste inchangé
(décision HUD validée) ; valeurs, chiffres et anneaux sont indifférents à la
langue et restent intacts.

- Méthode : copies natives de tuiles dans f0 uniquement — t040 (0x140) :=
  copie de t041 (P natif) ; t041 (0x141) := copie de 0x1D6 (V natif, non
  référencé dans la page0 EN). La carte DF9BB2 est intacte (les lignes 2-3
  référencent toujours 0x140/0x141) ; le moteur peint donc « PV » aux deux
  emplacements.
- La police du panneau de statut (PATTERNS) ne doit PAS être utilisée pour la
  barre du bas : deux jeux de glyphes distincts dans page0.
- Intégration au pipeline par le drapeau projet `bottom_bar_pv` (module
  `thg_bottom_bar.py`). Drapeau éteint ⇒ alpha31 à l'octet près avec les
  champs HUD ; drapeau éteint + champs HUD vidés ⇒ alpha30 à l'octet près.

- **Démontré** : barre d'exploration à la frame 53500 « PV 62/62 » /
  « ACT 8/8 » et barre de portraits à la frame 52900 « PV 99 » / « PV 62 »
  (run `bottom_bar_pv32_53500_dump`, complet 53820, exit 0) ; panneau de
  statut resté en français ; CHR runtime 0x140==P / 0x141==V non écrasées
  par le moteur.
- **Supposé** : barre de bataille — référence les mêmes tuiles, carte
  inchangée, CHR runtime==statique en bataille (alpha29) ; chaîne de faits
  démontrés solide mais aucune capture directe du candidat.
- **Non testé** : capture native de la barre de bataille sur le candidat.

## Démontré / supposé / non testé

- **Démontré** : références japonaises de chaque libellé (HUD japonais et
  textes sources) ; rendu natif du candidat `8b50ac64…` à la frame 53500
  (31/31 tuiles de glyphes, 0 échec mot de carte/valeur/deux-points, run
  `work/emulation/hud_sp_faible_r2_53500_dump`) ; régression alpha30 à
  l'octet près avec les champs HUD vidés ; largeurs mesurées dans l'éditeur
  (ATTAQUE 28/32, SP 8/8, FAIBLE 21/24).
- **Supposé** : les tuiles libres page0 réutilisées sont sûres hors du panneau ;
  le biseau 1 px approxime le style manuel d'origine.
- **Non testé** : relecture en contexte de l'ensemble des dialogues utilisant
  ces termes ; autres contextes du panneau (valeurs longues, variantes
  d'icônes élémentaires) ; interaction manuelle complète de l'éditeur ;
  CRT/matériel réel. Ces termes restent des choix éditoriaux à revérifier lors
  de la relecture complète.

## Historique des décisions

- 13 décembre 2026 : catégorie HUD créée (dix libellés, premiers choix PM/ELEM).
- 14 décembre 2026 : validation sémantique sur le japonais — SP (pas PM),
  FAIBLE (pas ELEM), GARDE AV/GARDE AR harmonisés ; bug de peinture SP corrigé
  (`apply()` peignait tout texte français, même identique à l'anglais) ;
  candidat `8b50ac64…` prouvé nativement, 0 échec.
- 14 décembre 2026 (alpha32) : barre d'action du bas « PV » adoptée via le
  drapeau `bottom_bar_pv` ; preuve native sur le candidat `c8a52327…`
  (barres exploration + portraits, frame 53500) ; reconstruction pipeline
  `d1178b68…` identique au candidat à l'octet près hormis le champ checksum
  SNES (0x7fdc..0x7fdf) recalculé par le pipeline — corps identique, preuve
  native transposable. Régressions : drapeau éteint + HUD = alpha31 ;
  drapeau éteint + HUD vidés = alpha30, toutes deux à l'octet près.
- 14 décembre 2026 (alpha33) : deux-points rétablis sur ATTAQUE:, GARDE AV:
  et GARDE AR: ; candidat `3c09c0ec…` prouvé nativement frame 53500
  (31/31 tuiles, 0 échec). **Noms propres Red/Blue conservés** (voir la
  section « Noms propres » ; `naming_policy33.json`, 0 échec) : aucune
  retouche ROM pour cette décision.