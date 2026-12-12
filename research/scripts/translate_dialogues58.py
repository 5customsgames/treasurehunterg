import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={'D09BF96': 'Bienvenue dans notre petit village de Ravi. Reposez-vous bien.', 'D09BFDD': "Ce n'est pas une auberge, mais vous pouvez passer la nuit ici.", 'D09C060': "Vous n'avez pas assez d'argent.", 'D09C074': "Hmm... Sans assez d'argent, ça va être difficile...", 'D09C0C8': 'Tu peux dormir dans le lit.', 'D09C0DC': 'La chambre est au fond. Reposez-vous bien.', 'D09C0FD': 'Votre chambre est au premier étage. Reposez-vous bien.', 'D09C11E': "Pardon, c'est un peu étroit. Vous pouvez dormir par là ?", 'D09C161': 'Vous êtes bien reposés ? Bonne route !', 'D09C188': "Tu as l'air en forme !", 'D09C19A': 'Bonjour ! Bon courage !', 'D09C1F6': 'Un instant, je vous prie.', 'D09C20D': 'Pour dormir, voyez au comptoir.', 'D09C230': 'Hé ! Il faut payer !', 'D09C292': 'Vous ne vous reposez pas ? Nos lits sont si moelleux ! Restez donc dormir ici.'}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch58.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={'D09C0DC': 'JP chambre au fond, précision conservée.', 'D09C0FD': 'JP2階 premier étage français au-dessus rez-de-chaussée.', 'D09C161': 'JP souhaite bon départ, pas nécessairement invitation revenir.', 'D09C20D': 'JP demande de passer au comptoir pour séjour ; pas directement réclame paiement.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_accueil_auberge.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')











