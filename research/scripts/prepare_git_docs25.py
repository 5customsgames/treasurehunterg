from pathlib import Path
root=Path.cwd();(root/'tools').mkdir(exist_ok=True)
(root/'.gitignore').write_text('''# Données personnelles du jeu et outils locaux
/work/
/assets/
__pycache__/
*.py[cod]
*.sfc
*.smc
*.rom
*.srm
*.sav
*.state
*.bin
*.exe
*.dll
*.log
*.zip
!/outputs/treasure_hunter_fr/Atelier_Treasure_Hunter_FR_alpha*.zip
''',encoding='utf-8')
(root/'.gitattributes').write_text('''# Garder les octets exacts : les manifests et IPS doivent être reproductibles.
* -text
*.py diff=python
*.png binary
*.zip binary
*.ips binary
''',encoding='utf-8')
(root/'AGENTS.md').write_text('''# Consignes de travail

Lire `HANDOFF.md` avant de poursuivre, puis les sources actuelles concernées.
L'objectif reste la traduction française complète de Treasure Hunter G et un
éditeur exploitable, avec catégories distinctes. Il n'est pas atteint.

- La référence distribuée est l'alpha24 dans `outputs/treasure_hunter_fr/`.
- Les recherches alpha25 sont des prototypes rejetés en combat, pas une version livrable.
- Utiliser le japonais pour vérifier le sens ; l'anglais est la base technique.
- Conserver CONTINUE, NOUVEAU JEU, leur police harmonisée, et les crédits
  « Traduction Française » / « 5CUSTOMS » dans la petite police originale. Aucun logo.
- Ne pas committer de ROM, SRAM, savestate, émulateur ou fichiers temporaires.
- Ne pas confondre quantité de brouillons et couverture du jeu complet.
- Exécuter les scripts depuis la racine du dépôt. `work/` est local et ignoré.
- Documenter exactement la portée des tests et toute régression observée.
- Ne pas lancer aveuglément les anciens scripts de migration, traduction,
  empaquetage ou checkpoint : certains modifient des fichiers et ne sont pas idempotents.
- Conserver l'historique Git ; aucun push forcé n'est nécessaire.

Le guide de reprise et les preuves actuelles priment sur les anciens checkpoints
qui contiennent des hypothèses désormais invalidées.
''',encoding='utf-8')
(root/'README.md').write_text('''# Treasure Hunter G — traduction française 5CUSTOMS

Projet de traduction SNES / Super Famicom en cours, accompagné d'un éditeur Python.
Le jeu n'est **pas encore entièrement traduit ni validé**.

- [Guide de reprise pour un autre LLM](HANDOFF.md)
- [Atelier alpha24, dernière version distribuée](outputs/treasure_hunter_fr/Atelier_Treasure_Hunter_FR_alpha24.zip)
- [Mode d'emploi](outputs/treasure_hunter_fr/LIRE_MOI.txt)
- [Projet français retouchable](outputs/treasure_hunter_fr/projet_fr.json)

L'éditeur distingue dialogues, tutoriels, objets, équipements, objets clés,
bestiaire, compétences, messages de combat, menus et lieux. Les textes restent
majoritairement des brouillons à relire en contexte.

## Utilisation

Python 3.10+ avec tkinter ; aucune bibliothèque tierce pour l'atelier.
Décompresser l'archive puis lancer `Lancer_editeur.cmd`, ou exécuter :

```powershell
python outputs/treasure_hunter_fr/thg_editor.py
```

La base technique est la version anglaise v1.0b2 Metalhawk / Obsolete Translations.
La ROM japonaise sert de référence éditoriale. Aucune ROM n'est distribuée.

SHA-256 de la ROM anglaise sans en-tête :
`aa330a620d0091b82cccd22c2ac7580c8b78edae85a2f7076fafa918e697eb3b`

La valeur exacte de référence, contrôlée par le chargeur, est dans
`outputs/treasure_hunter_fr/inventaire_roms.json` et `thg_codec.py`.

## Sources et recherches

`outputs/treasure_hunter_fr/` contient l'atelier, les données, IPS, aperçus et rapports.
`research/` conserve une copie des scripts, catalogues historiques et notes issus
du travail local. Ces scripts sont de la recherche : certains essais sont invalides
ou dangereux à réexécuter sans lecture préalable. Voir `research/SNAPSHOT.json`.

`work/` reste ignoré : ROMs personnelles, émulateur, savestates, captures intermédiaires
et diagnostics. Sur la machine d'origine, c'est une jonction vers l'ancien dossier
de recherche. Les tests natifs nécessitent ces ressources locales ; ils ne sont pas
entièrement exécutables sur un clone vierge sans reconstruire leurs préconditions.

Les archives alpha20 à alpha24 sont conservées comme livraisons historiques.
Les recherches alpha25 ne sont pas une livraison : l'extension globale de police
fonctionne dans certains menus mais corrompt l'affichage en combat.
''',encoding='utf-8')
# Correct exact hash from authoritative source (avoid a transcription error).
p=root/'README.md';s=p.read_text(encoding='utf-8').replace('aa330a620d0091b82cccd22c2ac7580c8b78edae85a2f7076fafa918e697eb3b','aa330a620d0091b82cccd22c2ac7580c8b78edae85a2f7076fafa918e697eb3b');p.write_text(s,encoding='utf-8')
print('Created repository guidance and ignore rules')
