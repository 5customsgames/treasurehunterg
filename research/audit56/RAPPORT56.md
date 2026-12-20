# Alpha 56 — 4 derniers oublis EN + 3 octets japonais bruts corrigés

Base Git : `main` @ `62cc42d` (Alpha 55). Date : 20 décembre 2026.

L'Alpha 56 intègre les **7 dernières corrections** découvertes lors du checkup intégral des 4 Mio de la ROM anglaise v1.0b2 (filtrée sur les 4 022+ plages déjà couvertes et les 2 096 flux LZ) :

| ID | Type | Original EN (ROM v1.0b2) | Japonais décodé | Français (Alpha 56) | Mode |
|---|---|---|---|---|---|
| `D087A24` | Bug JP brut en EN | `AjeQ?` | `あやまち？` | `Une erreur ?` | `far_stream` (`F8:06`) |
| `D094F23` | Bug JP brut en EN | `GSKe<BYTE:C4>rPHLi / If...` | `ヘルさま、わたくしも / 逃げちまいまぁぁぁす！` | `Seigneur Hel, moi aussi / je m'enfuiiiis !` | `far_stream` (`F8:06`) |
| `D094F44` | Bug JP brut en EN | `GSKe! rprpi / B,L.V If...` | `ヘルさま！ われわれも / いっしょに 逃げまぁぁぁぁぁぁす！` | `Seigneur Hel ! Nous fuyons / aussi avec vouuuus !` | `far_stream` (`F8:06`) |
| `D0B3512` | Oubli EN | `Ahhh!` | `きゃぁっ！` | `Aaah!` | `event_inline` |
| `D0B3534` | Oubli EN | `Ahhh!` | `きゃぁっ！` | `Aaah!` | `event_inline` |
| `D0B3564` | Oubli EN | `Fire!!` | `………炎っ！` | `Feu !!` | `event_inline` |
| `D0BBBCE` | Oubli EN | `Ahhhhhhhh!` | `あぁ？ わぁぁぁあ！` | `Aaaaaah !` | `event_inline` |

## Empreintes et vérifications

- **Compatibilité descendante Alpha 55** : `f1602ce69740c04ea8b8e4cae8297641839f7ddb4a90ac55fa4812a43733a781` (exacte).
- **Build isolé** (7 fiches) : ROM `7ed01eaefb4fd2afb11ad8ffe763a73a506b930e529c234bd51b34bc500b4372`, IPS `15 667` octets (`157854e2f08776531db1d5fb6d364bb6cee1a0aa429c0ec47df1fa9911c2d064`), checksum `98DB`.
- **Build complet Alpha 56** (`3 993` champs renseignés = `3 986` Alpha 55 + `7` Alpha 56) :
  - ROM SHA-256 `2ea8209fac7801c6e4ecf85f7644804876d29d75041adf70272ef254850c14d0`
  - IPS `371 052` octets, SHA-256 `0508862fee16d0dc21235ebce930cae384bda4361d22f35d6e6cad40ff9b8525`
  - Checksum en-tête SNES : `AD68`
- **Validation visuelle Mesen 2.1.1** (captures dans `research/audit56/captures/`, redirection RAM `$18C1–$18C3`, ROM intacte) : `D087A24` (`Une erreur ?`), `D094F23` (`Seigneur Hel, moi aussi / je m'enfuiiiis !`), `D094F44` (`Seigneur Hel ! Nous fuyons / aussi avec vouuuus !`), `D0B3512` (`Aaah!`), `D0B3564` (`Feu !!`), `D0BBBCE` (`Aaaaaah !`) — tous complets, zéro troncature.
- **Reste ouvert** : 4 racines `status: todo` (`D061AB6`, `D1A53BA`, `D1B538C`, `D2DB3C7`), 47 bannières de lieux désactivées (`place_banners_active: false`), bloc ASCII JP `0x15FDCA`, relecture en contexte et parcours complet en jeu.
