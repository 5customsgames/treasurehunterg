from pathlib import Path
base=Path('work/package_alpha13.py').read_text(encoding='utf-8');prefix=base[:base.index("f=r/'LIRE_MOI.txt'")];prefix=prefix.replace('alpha13','alpha14').replace('==2614','==2734').replace('FF708 displays J. Red','18FDED displays Un seul Red suffit').replace('displays J. ALICE','displays Un seul ALICE suffit').replace('Original three scenes','Original five scenes')
body='''f=r/'LIRE_MOI.txt';s=f.read_text(encoding='utf-8').replace('ALPHA 0.13','ALPHA 0.14',1).replace('2 614 champs','2 734 champs').replace('1 998 répliques, dont 128 passages de tutoriel','2 118 répliques, dont 130 passages de tutoriel').replace('Tutoriels : 128 répliques','Tutoriels : 130 répliques').replace('alpha13.ips','alpha14.ips');s+='''+repr('''
ALPHA 0.14
120 répliques supplémentaires : roi démon, soldats, Falua, Rekur,
auberge et livre des sept lieux. Deux consignes de statues rejoignent
Tutoriels, qui compte désormais 130 répliques classées.
Deux autres occurrences du nom du héros ont été rétablies depuis le JP.
L'exception reste limitée aux cinq signatures source exactes du projet.
Sur le build livré, l'ouverture et un lecteur de la nouvelle réplique
ont été vérifiés avec Red puis ALICE. Les scènes originales et le nom
de combat B069 restent à vérifier. Le jeu demeure partiellement traduit.
''')+''';f.write_text(s,encoding='utf-8')
f=r/'notes_techniques.txt';s=f.read_text(encoding='utf-8').replace('NOTES TECHNIQUES ALPHA 0.13','NOTES TECHNIQUES ALPHA 0.14');s+='''+repr('''
ALPHA 0.14 — CINQ NOMS RÉTABLIS
D18FCEB et D18FDED rejoignent les trois signatures anglaises existantes.
Seul F8:0C00 est restauré, avec contrôle du flux exact et du nom courant.
Le nouveau diagnostic entre dans D18FDED depuis la première scène ; il
ne valide ni ce combat dans son contexte, ni la copie de nom de combat.
Le livre des sept lieux emploie les formes courtes des noms des grottes
pour conserver les cadres anglais : aucun lieu n'a été ajouté ni déplacé.
Les corrections JP distinguent encore fées et Gardiens, menaces et dons,
regrets de guerre et approbation, récompenses bloquées et absence de biens.
''')+''';f.write_text(s,encoding='utf-8')
f=r/'etat_projet.json';d=json.loads(f.read_text(encoding='utf-8'));d.update(version='alpha 0.14',built_rom_sha256=sha(rom),total_french_drafts=2734);d['dialogs'].update(french_drafts=2118,tutorials_classified=130,restored_dynamic_names=5);f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\\n',encoding='utf-8')
for run,n,out in [('alpha14_opening_final',3100,'apercu_intro_fr.png'),('alpha14_alias_default_final',3100,'apercu_nom_red_fr.png'),('alpha14_alias_renamed_final',3100,'apercu_nom_modifie_fr.png')]:shutil.copyfile(Path('work/emulation')/run/f'frame{n:05d}.png',r/out)
old=json.loads((r/'manifest_files.json').read_text());files=[f.replace('alpha13','alpha14') for f in old]
(r/'manifest_files.json').write_text(json.dumps({f:sha(r/f) for f in files},indent=2)+'\\n',encoding='utf-8');archive=r/'Atelier_Treasure_Hunter_FR_alpha14.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files+['manifest_files.json']:z.write(r/f,f)
with zipfile.ZipFile(archive) as z:z.extractall('work/package_check_alpha14')
print('Packaged',archive.stat().st_size)
'''
Path('work/package_alpha14.py').write_text(prefix+body,encoding='utf-8')
