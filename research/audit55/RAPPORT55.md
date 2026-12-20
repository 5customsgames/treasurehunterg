# Alpha 55 — Synchronisation Git et intégration des 147 oublis vérifiés

Base Git : `main` @ `e012d422b0368417192f6df7b50c15f02fe11b62` (Alpha 54). Date : 20 décembre 2026.

L'Alpha 55 synchronise d'abord le dépôt Git avec `Atelier_Treasure_Hunter_FR_alpha54.zip` (`projet_fr.json` à 948 assets + métadonnée `D2DB3C7`), puis intègre **147 chaînes anglaises vérifiées absentes de la ROM Alpha 54** (sans prétendre que le jeu entier est traduit ni validé en émulateur).

## Contenu du lot Alpha 55 (147 fiches)

| Famille | Nombre | Stratégie d'écriture |
|---|---:|---|
| Consignes de combat `F8:1E` hors table (`D02793F`, `D02796C`, `D027979`) | 3 | En place (`event_inline`, 0 pointeur modifié) |
| Don du prêtre (`D09E0FE`, repéré dans `ouverts.tsv`) | 1 | En place (`event_inline`, `Offrez 50 Giv.`) |
| Cartes de présentation / générique de fin (`D05D4FD`–`D05D70F`, en-tête `0561d88b0f` identique à `D05D513`–`D05D6F9`) | 12 | `event_inline` ou `far_stream` (`F8:06` / trampoline) |
| Répliques et exclamations événementielles (`0F`, `10`, `0E 81`, issues de `probables.tsv`) | 131 | `event_inline` ou `far_stream` (`F8:06` / trampoline) |
| **Total intégré** | **147** | **53 `inline`, 46 `F8:06` jump, 48 trampolines `E4..EC`** |

## Éléments exclus (déjà couverts)

Les **14 entrées `suite de fenêtre`** de `research/audit47/probables.tsv` (`D09E076`, `D0A2785`, `D0A32F6`, `D0A6559`, `D0A7066`, `D0A71AA`, `D0AAD0D`, `D0B11F6`, `D0B4C62`, `D0F2C83`, `D0F2E2E`, `D0F2ECA`, `D191743`, `D1949DB`) ont été vérifiées une par une : **leurs 14 parents immédiats sont déjà relocalisés par `F8:06` dans Alpha 54 et absorbent déjà leur fin en français.** Elles ne sont donc pas modifiées.

## Vérifications exécutées

- **Compatibilité descendante Alpha 54** : compiler le projet Alpha 54 avec le nouveau pipeline produit exactement `c5116399eab427e3f06f052a89c454d612b1ebd88ea4079e087f2e29bd289ae0`.
- **Zéro chevauchement** : les 147 plages ne chevauchent aucune entrée/asset Alpha 54 ni entre elles.
- **Build isolé** (147 champs) : ROM SHA-256 `9663103e066eeb6fed721ed9819afa6a15122efec3c40199ff2735096442b2f0`, IPS `19 647` octets (`65dc9bac254df3387510519826f21e997f35e917ecfef6e8c07e4b1e8d8034b1`), checksum en-tête `650F`.
- **Build complet Alpha 55** (`3 986` champs renseignés = `3 839` Alpha 54 + `147` Alpha 55) :
  - ROM SHA-256 `f1602ce69740c04ea8b8e4cae8297641839f7ddb4a90ac55fa4812a43733a781`
  - IPS `370 799` octets, SHA-256 `3b70fab4ddccf15ef3878d5d3204e6b316399584963d71197d6a4a9d180c0dd6`
  - Checksum en-tête SNES : `069C`
  - Réapplication de l'IPS sur la ROM anglaise v1.0b2 identique octet pour octet.
- **Contrôle binaire des 147 fiches** : terminateurs `FE`/`FF` intacts, en-têtes/suites externes intacts (comparés à Alpha 54 pour le build complet), contenu inline et cibles `F8:06` / trampolines `E4..EC` décodés et vérifiés octet par octet.
- **Validation Mesen 2.1.1 (`D:\Mesen\Mesen.exe`) réussie** — captures archivées dans `research/audit55/captures/` :
  - **Écrans naturels** : `intro_fr.png` (accents `é`/`è`), `titre_logo_fr.png`, `titre_menu_fr.png` (`Traduction Française` / `5CUSTOMS`, `NOUVEAU JEU` / `CONTINUE`), `menu_statut_fr.png` (`OBJETS`/`TALENTS`/`RÉGLER`/`QUITTER`, `NIV : 1`, `PV`, `SP`, `ATTAQUE`, `GARDE AV`, `GARDE AR`, `VITESSE`, `CRITIQUE`, `ESQUIVE`, `FAIBLE` parfaitement alignés), `reglages_fr.png` (`CURSEUR COMBAT`, `CURSEUR MENU`, `TOUCHES`, `SON`, `DÉBUT`/`MÉMOIRE`, `BASE`/`PERSO`, `MONO`/`STÉRÉO`), `pnj_dialogue_fr.png` et `pnj_bien_sur_fr.png` (depuis copie privée de `treasure.mss`).
  - **6 rendus Alpha 55 exécutés par le vrai moteur 65816** (redirection RAM `$18C1–$18C3` à la lecture de `94:A0BD`, ROM intacte) :
    - `D09E0FE` (`event_inline`) : `Offrez 50 Giv.` — complet, 0 troncature.
    - `D05D4FD` (`F8:06` jump) : `Marchands` — complet.
    - `D05D5D2` (`F8:06` jump + majuscule accentuée `É`) : `Équipe de la pyramide` — complet.
    - `D05D6A7` (trampoline `E4..EC`) : `Mio la mage` — complet.
    - `D15DAA9` (trampoline `E4..EC`) : `Je vois !` — complet.
    - `D1AF75D` (`F8:06` jump, 2 lignes + `ù`) : `ATTENTION ! / Regardez où vous marchez !` — complet.
  - **Limite assumée** : ces 6 rendus valident le décodage 65816, les polices et les sauts/trampolines, mais les déclencheurs naturels, combats (dont les 3 `F8:1E` hors table) et crédits de fin complets restent à parcourir. Toutes les 147 fiches restent au statut `draft`.

## Reste ouvert

- `D094F44` (`0x094F44`, fragment anglais entouré d'octets divergents EN/JP — à inspecter dans Mesen / désassemblage).
- `4` racines en `status: todo` (`D061AB6`, `D1A53BA`, `D1B538C`, `D2DB3C7`).
- `47` bannières de lieux désactivées (`place_banners_active: false`).
- `ouverts.tsv` (dont `246` pistes avec ≥ 4 kana / ponctuation JP à trier).
- Relecture en contexte et test complet en émulateur (Mesen) / console.

## Reproduction

```powershell
python -B research/audit55/check_and_build.py work/en.sfc work/alpha55
python -B research/audit55/package.py work/alpha55/projet_fr_alpha55.json outputs/treasure_hunter_fr/Atelier_Treasure_Hunter_FR_alpha55.zip
```
