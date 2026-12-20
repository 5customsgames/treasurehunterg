# Treasure Hunter G — Traduction française (`0.58`)

Traduction française de **Treasure Hunter G** (SNES / Super Famicom), accompagnée d'un éditeur Python (`tkinter`).
Le jeu compte **3993 champs renseignés** (majoritairement au statut `draft`), construits sur la ROM anglaise v1.0b2 et vérifiés face à la ROM japonaise.

## Version actuelle : `0.58`

- [Atelier `0.58` (éditeur + projet)](outputs/treasure_hunter_fr/Atelier_Treasure_Hunter_FR_0.58.zip)
- [Patch IPS US → FR `0.58`](outputs/treasure_hunter_fr/Treasure_Hunter_G_FR_0.58_US.ips) (`371070` octets, SHA-256 `4490ac5298f132873df0cc1422cd254332df7cf6f0ca358e82e3e998f0118e1c`)
- [Patch IPS JP → FR `0.58`](outputs/treasure_hunter_fr/Treasure_Hunter_G_FR_0.58_JP.ips) (`1232919` octets, 3 Mio → 4 Mio, SHA-256 `f477e90b7c6b2c36ac258b65764c446f10676559982c7707e58a268d74289dbb`)
- [Projet français retouchable](outputs/treasure_hunter_fr/projet_fr.json)
- [Glossaire terminologique](outputs/treasure_hunter_fr/GLOSSAIRE.md)
- [Rapport `0.58` (cohérence EN / FR / JP)](research/audit_0.58/RAPPORT_0.58.md)

| Image | Taille | SHA-256 |
|---|---:|---|
| Base anglaise v1.0b2 (sans en-tête) | 4 194 304 octets | `aa330a620d0091b82cccd22c2ac7580c8b78edae85a2f7076fafa918e697eb3b` |
| Base japonaise originale (sans en-tête) | 3 145 728 octets | `683f5755fdce9c073561d5907f9182884eb203d4e52f84488440dd8dd8223005` |
| ROM FR `0.58` compilée (checksum `77D7`) | 4 194 304 octets | `59b0cbc163b7cb96fab69dba7eed6f5c8f0a6e7010c5e6becb3f8f5e459829b9` |

## Utilisation

Prérequis : Python 3.10+ avec `tkinter` (aucune bibliothèque tierce pour l'atelier).
Décompresser [Atelier_Treasure_Hunter_FR_0.58.zip](outputs/treasure_hunter_fr/Atelier_Treasure_Hunter_FR_0.58.zip) puis lancer `Lancer_editeur.cmd`, ou exécuter depuis la racine du dépôt :

```powershell
python outputs/treasure_hunter_fr/thg_editor.py
```

Aucune ROM, sauvegarde SRAM ni savestate n'est distribuée dans ce dépôt (`work/` est ignoré par Git).

## Ce qui est couvert

- **Dialogues & tutoriels** (`2 908 / 2 912` entrées traduites), **intro** (`20` lignes), **crédits de fin** (`31` lignes).
- **Objets, équipements, objets clés** (`414` champs), **bestiaire** (`105`), **compétences** (`80`), **lieux** (`28`).
- **Menus, écran titre, réglages, touches, commandes d'inventaire, panneau de statut et barre d'action** (`PV`/`ACT`, `NIV`, `SP`, `ATTAQUE`, `VITESSE`, `GARDE AV`/`GARDE AR`, `CRITIQUE`, `ESQUIVE`, `FAIBLE`).
- **Messages, bandeau et consignes de combat** (`N000`/`N001` recâblés, `39/39` alias de table + `3` consignes `F8:1E` hors table).
- **Correctifs d'audit & cohérence (Alpha 49 → `0.58`)** : `115` fiches d'audit, `147` oublis vérifiés (dont `12` cartes du générique de fin et `D09E0FE`), `4` derniers oublis EN + `3` bugs JP bruts laissés dans la ROM anglaise (`D087A24`, `D094F23`, `D094F44`), harmonisation `DEF` → `GARDE` et alignements EN/FR/JP (dont `D05E425`, `D1AF951`, `D1AF9AC`, `Roi obscur`, `Geai`, `Koropokkuru`, `Nekobaba`).

## Validations et limites restantes

- **Mesen Windows 2.1.1** : intro, écran titre (`Traduction Française` / `5CUSTOMS`, `NOUVEAU JEU` / `CONTINUE`), menu principal, panneau de statut, réglages, premier PNJ, ainsi que des rendus ciblés 65816 (sauts `F8:06`, trampolines `E4..EC`, écritures en place et correctifs JP bruts) vérifiés visuellement. Voir `research/audit55/RAPPORT55.md` et `research/audit56/RAPPORT56.md`.
- **Encore ouvert** :
  - `4` racines `status: todo` non confirmées comme dialogues autonomes (`D061AB6`, `D1A53BA`, `D1B538C`, `D2DB3C7`).
  - `47` bannières de lieux (`0x2472A7–0x2473EF`) conservées **inactives** (`place_banners_active: false`) : table morte non référencée (`research/audit57/RAPPORT57.md`).
  - Relecture en contexte et parcours complet du jeu en émulateur / sur console physique.

## Historique et documentation

- [Rapport Alpha 57 (polish & enquête bannières)](research/audit57/RAPPORT57.md)
- [Rapport Alpha 56 (oublis EN & bugs JP bruts)](research/audit56/RAPPORT56.md)
- [Rapport Alpha 55 (147 oublis vérifiés & Mesen)](research/audit55/RAPPORT55.md)
- [Rapport global d'audit ROM](RAPPORT_GLOBAL_PROJET_ET_AUDIT_ROM_2026-12-20.md)
- [État détaillé et pièges](HANDOFF.md) · [Guide de reprise LLM](REPRISE_LLM.md) · [Mode d'emploi](outputs/treasure_hunter_fr/LIRE_MOI.txt)
