from pathlib import Path
base=Path('work/package_alpha14.py').read_text(encoding='utf-8');prefix=base[:base.index("f=r/'LIRE_MOI.txt'")].replace('alpha14','alpha15').replace('==2734','==2854').replace('Restored 18FDED displays Un seul Red suffit with default name','Restored190EA2 displays Retrouvons Rain et Ponga').replace('Same diagnostic displays Un seul ALICE suffit after five-letter WRAM name fixture','Same diagnostic displays Retrouvons ALICE et BORIS after five-letter WRAM name fixtures').replace("renamed_fixture=dict(address='7E:1B5F',frame=2900,name='ALICE')","renamed_fixture=dict(frame=2900,names={'7E:1B71':'ALICE','7E:1B7A':'BORIS'})").replace('Original five scenes','Original restored-name scenes')
body='''f=r/'LIRE_MOI.txt';s=f.read_text(encoding='utf-8').replace('ALPHA 0.14','ALPHA 0.15',1).replace('2 734 champs','2 854 champs').replace('2 118 répliques','2 238 répliques').replace('alpha14.ips','alpha15.ips');s+='''+repr('''
ALPHA 0.15
120 nouvelles répliques : carnet, grotte d'Herman, parcours des Ooparts,
portraits, marchands et retour à Babel. Les montants natifs restent intacts.
La demande de retrouver Rain et Ponga emploie désormais les noms courants
du joueur, comme en japonais. Six signatures source permettent seulement
les commandes de noms exactement répertoriées, dans leur ordre d'origine.
L'ouverture et ce lecteur ont été contrôlés sur le build livré : Rain et
Ponga, puis ALICE et BORIS, tiennent sur une ligne. Ces noms de test ont été
chargés uniquement en mémoire dans un diagnostic. Les scènes originales,
les achats/ventes et le changement de nom au démarrage restent à vérifier.
''')+''';f.write_text(s,encoding='utf-8')
f=r/'notes_techniques.txt';s=f.read_text(encoding='utf-8').replace('NOTES TECHNIQUES ALPHA 0.14','NOTES TECHNIQUES ALPHA 0.15');s+='''+repr('''
ALPHA 0.15 — NOMS DES COMPAGNONS
RESTORED_PLAYER_NAMES associe chaque signature à sa séquence de commandes
attendue. 190EA2 autorise uniquement F8:0C02 puis F8:0C03 ; les cinq autres
signatures gardent F8:0C00. Inversion des acteurs et saut injecté refusés.
Le diagnostic remplace les noms aux adresses 7E:1B71 et 7E:1B7A par ALICE
et BORIS, cinq glyphes chacun. Aucun code de jeu distribué n'est modifié.
Les glyphes 387皮 et 265肉 ont confirmé 皮肉, ironie, avant insertion du
brouillon. Une hypothèse initiale de salutations a été rejetée avant écriture.
26 contrôles de construction et 24 vérifications d'éditeur passent.
''')+''';f.write_text(s,encoding='utf-8')
f=r/'etat_projet.json';d=json.loads(f.read_text(encoding='utf-8'));d.update(version='alpha 0.15',built_rom_sha256=sha(rom),total_french_drafts=2854);d['dialogs'].update(french_drafts=2238,restored_dynamic_names=6);f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\\n',encoding='utf-8')
for run,n,out in [('alpha15_opening_final',3100,'apercu_intro_fr.png'),('alpha15_alias_default_final',3100,'apercu_compagnons_fr.png'),('alpha15_alias_renamed_final',3100,'apercu_compagnons_modifies_fr.png')]:shutil.copyfile(Path('work/emulation')/run/f'frame{n:05d}.png',r/out)
old=json.loads((r/'manifest_files.json').read_text());files=[f.replace('alpha14','alpha15').replace('apercu_nom_red_fr.png','apercu_compagnons_fr.png').replace('apercu_nom_modifie_fr.png','apercu_compagnons_modifies_fr.png') for f in old]
(r/'manifest_files.json').write_text(json.dumps({f:sha(r/f) for f in files},indent=2)+'\\n',encoding='utf-8');archive=r/'Atelier_Treasure_Hunter_FR_alpha15.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files+['manifest_files.json']:z.write(r/f,f)
with zipfile.ZipFile(archive) as z:z.extractall('work/package_check_alpha15')
print('Packaged',archive.stat().st_size)
''';Path('work/package_alpha15.py').write_text(prefix+body,encoding='utf-8')
