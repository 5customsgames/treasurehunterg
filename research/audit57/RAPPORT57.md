# Alpha 57 — Passe de polish terminologique et conclusion sur `place_banners`

Base Git : `main` @ `08b0e14` (Alpha 56). Date : 20 décembre 2026.

## 1. Passe de polish (30 fiches retouchées, `draft`)

- **26 descriptions d'équipements (`I042.description` à `I066.description`, `I070.description`)** : harmonisation **`DEF` → `GARDE`** conformément à `GLOSSAIRE.md` et aux annonces de combat. Toutes les largeurs restent ≤ 218 px (limite 224 px).
- **`D029ACC`** (`　うおおお！`) : `  Whoa !` → **`  Ouah !`**
- **`D029AE0`** (`　ひゃふぅぅ！`) : `  Gyah !` → **`  Hiya !`**
- **`D029B71`** (`　きゃぁぁぁ！`) : `  Yii !` → **`  Aïe !`**
- **`D0A2978`** (`おれいは どのくらいはらえばいいのかな？`) : ajout du `?` final manquant (*« Combien voulez-vous ? »*).

## 2. Conclusion de l'enquête sur les 47 bannières de lieux (`0x2472A7–0x2473EF`)

L'analyse statique complète des 4 Mio de la ROM anglaise v1.0b2 confirme que ce bloc est **non référencé (table morte/reliquat JP)** :
- `0` table de pointeurs 16 bits contiguë vers `F2A7..F3EA` sur l'ensemble des 4 Mio.
- `0` pointeur 24 bits vers `C8:F2A7` ou `48:F2A7`.
- `0` référence `LDA #$C8` proche de `F2`/`F3` dans les banques de code `00..05` (les motifs `A7 F2` en banque `84` à `0x021AB3` sont des opcodes `AND $F2`/`LDA $F2`, et ceux en banque `82` à `0x016AE3` sont une table locale sans lien avec banque `C8`).
- `28/47` bannières (`PB007`, `PB008`, `PB016`, `PB017`, `PB022`–`PB046`) conservent des octets japonais bruts dans la ROM EN v1.0b2 (`PB002` porte encore `"Iraato"` alors que `P002` utilise `"Irato Forest"`).
- Cohérent avec les tests Mesen antérieurs (0 lecture, 0 différence sur 1 175 frames).

**Décision : `place_banners_active` reste `false`.** Ne pas injecter ce bloc tant qu'un consommateur réel n'est pas découvert.
