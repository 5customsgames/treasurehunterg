import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={'D09C2CE': 'Vous partez déjà !? Quelque chose ne va pas ? Reposez-vous dans la chambre au fond.', 'D09C308': 'Vous partez alors que vous avez payé !? Reposez-vous donc !', 'D09D292': "Hé, vous ! N'entrez pas comme ça, voyons !", 'D09D2C8': "Pour dormir, payez d'abord au rez-de-chaussée !", 'D09D352': 'Bienvenue ! Articles au fond.', 'D09D37A': "Je n'ai pas grand-chose à vendre. Un monstre a eu mon fournisseur.", 'D09D3B0': "Bienvenue ! Le propriétaire a disparu, alors j'ai récupéré la maison pour y ouvrir une armurerie.", 'D09D3EF': 'Achetez donc quelque chose !', 'D09D416': 'Bienvenue ! Les articles sont là. Notre fierté : nous vendons aussi <F8:163A> pour femmes !', 'D09D454': "Quoi !? Tous les habitants étaient des monstres !? Je trouvais bien quelque chose d'étrange à mon retour de voyage...", 'D09D4AE': 'Il y a tant de morts par ici... Je les dépouille et je revends leurs affaires aux survivants.', 'D09D4E3': 'Les articles sont au fond.', 'D09D508': 'Bienvenue ! Que vous faut-il ?', 'D09D51B': "Enfin, j'aimerais le dire... Mais les monstres pullulent et les marchandises se font rares.", 'D09D551': 'Les articles sont si rares que les prix ont doublé. Désolé !'}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch59.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={'D09D292': 'JP reproche entrée sans permission, aucune mention clients dérangés.', 'D09D2C8': 'JP payer d’abord au1階 rez-de-chaussée français.', 'D09D37A': 'JP fournisseur victime monstre やられた, pas forcément capturé.', 'D09D416': 'Commande article EN163A conservée ; JP1639 différent à analyser en scène avant changer référence. Taille du nom natif prise en compte.', 'D09D51B': 'Suite09D508 formule interrompue ; pénurie due aux monstres.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_commercants.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')












