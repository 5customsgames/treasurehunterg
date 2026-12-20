# Version 0.58 — Cohérence trilingue EN / FR / JP

Base Git : `main` @ `caca054` (Alpha 57). Date : 20 décembre 2026.

Cette version applique **19 corrections trilingues** issues de l'audit complet EN / FR / JP et adopte la numérotation `0.58`.

| ID | Ancien FR | Nouveau FR (0.58) | Largeur / octets |
|---|---|---|---|
| `D05E425` | `Mail ! Ma jambe brûle !` | **`Mail ! / Mon amour brûle pour toi !`** | `33 B`, `[37, 169] px` |
| `D1AF951` | `<F8:0C00> !! Il y en a encore ?! / D’où sortent-ils tous ?!` | **`<F8:0C00> !! Pas encore ?! / Ils n'arrivent pas ?!`** | `42 B`, `[148, 128] px` |
| `D1AF9AC` | `D’où sortent-ils ?!` | **`Ils n'arrivent toujours pas ?`** | `29 B`, `[181] px` |
| `D1C6F2A` | `Seigneur des ténèbres !` | **`Roi obscur !`** | `12 B`, `[76] px` |
| `D19589A` | `Roi démooon !` | **`Roi obscuuur !`** | `14 B`, `[92] px` |
| `D05D6BB` | `Dr Hello et Polly` | **`Dr Hello et Geai`** | `16 B`, `[99] px` |
| `D05D5ED` | `Koropok.` | **`Koropokkuru`** | `11 B`, `[77] px` |
| `I063.name` | `<ICON:52>De Goose` | **`<ICON:52>Gants Goose`** | `12 B`, `[78] px` |
| `D196587` | `Waaah !` | **`Aaah !`** | `6 B`, `[40] px` |
| `D159D98` | `Scellement !!` | **`Le sceau !!`** | `11 B`, `[66] px` |
| `B077.name` | `Mémé chat` | **`Nekobaba`** | `8 B`, `[56] px` |
| `D0279E0` | `<F8:1E>Bats Mémé chat !` | **`<F8:1E>Bats Nekobaba !`** | `17 B`, `[97] px` |
| `D09BE60` | `Bienvenue à l'auberge de Sebia. / Ce sera <F8:04025E0170> Giv d'avance.` | **`Auberge de Sebia. / <F8:04025E0170> Giv d'avance. OK ?`** | `43 B`, `[105, 151] px` |
| `D0B768C` | `Oh ! Y a quelqu'un, là-bas !` | **`Oh ! Y a quelqu'un, là-bas !?`** | `29 B`, `[180] px` |
| `D0BEAA4` | `<F8:0C02> ! Interroge-le sur la / grotte des Koropokkuru du carnet / de Papa.` | **`<F8:0C02> ! Tu peux l'interroger / sur la grotte des Koropokkuru / du carnet de Papa ?`** | `76 B`, `[187, 186, 121] px` |
| `D0F2EE9` | `Allez, essaie, je t'en prie !` | **`Allez, tu veux bien essayer ?`** | `29 B`, `[181] px` |
| `D1B7449` | `<F8:1A00>Appris : <F8:18>` | **`<F8:1A00>Appris <F8:18>`** | `12 B`, `[145] px` |
| `D1B747A` | `<F8:1A00>Appris <F8:18>` | **`<F8:1A00>Appris <F8:18>`** | `12 B`, `[145] px` |
| `D1B74F9` | `<F8:1A00>Reçu <F8:18>` | **`<F8:1A00>Pris <F8:18>`** | `10 B`, `[130] px` |

## Empreintes

- ROM FR `0.58` (4 Mio) : `59b0cbc163b7cb96fab69dba7eed6f5c8f0a6e7010c5e6becb3f8f5e459829b9` (checksum en-tête `77D7`)
- IPS US → FR `0.58` (`371070` octets) : `4490ac5298f132873df0cc1422cd254332df7cf6f0ca358e82e3e998f0118e1c`
- IPS JP → FR `0.58` (`1232919` octets, 3 Mio → 4 Mio) : `f477e90b7c6b2c36ac258b65764c446f10676559982c7707e58a268d74289dbb` (réapplication sur base JP exacte `683f5755…` vérifiée identique octet pour octet à la ROM FR `0.58`)
- Total champs renseignés : **`3993`**
- Recompilation propre depuis `Atelier_Treasure_Hunter_FR_0.58.zip` vérifiée identique octet pour octet.

## Note `D1B74F9`

`Trouvé <F8:18>` dépasse la capacité en place de `11 octets` (`12 B`) ; voir la ligne retenue dans le tableau ci-dessus.
