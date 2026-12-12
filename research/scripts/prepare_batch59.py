from pathlib import Path
base=Path('work/translate_dialogues58.py').read_text(encoding='utf-8-sig');a=base.index('rows=');b=base.index("f=r/'projet_fr.json'",a)
rows={
'D09C2CE':"Vous partez déjà !? Quelque chose ne va pas ? Reposez-vous dans la chambre au fond.",
'D09C308':"Vous partez alors que vous avez payé !? Reposez-vous donc !",
'D09D292':"Hé, vous ! N'entrez pas comme ça, voyons !",
'D09D2C8':"Pour dormir, payez d'abord au rez-de-chaussée !",
'D09D352':"Bienvenue ! Les articles sont au fond.",
'D09D37A':"Je n'ai pas grand-chose à vendre. Un monstre a eu mon fournisseur.",
'D09D3B0':"Bienvenue ! Le propriétaire a disparu, alors j'ai récupéré la maison pour y ouvrir une armurerie.",
'D09D3EF':"Achetez donc quelque chose !",
'D09D416':"Bienvenue ! Les articles sont là. Notre fierté : nous vendons aussi <F8:163A> pour femmes !",
'D09D454':"Quoi !? Tous les habitants étaient des monstres !? Je trouvais bien quelque chose d'étrange à mon retour de voyage...",
'D09D4AE':"Il y a tant de morts par ici... Je les dépouille et je revends leurs affaires aux survivants.",
'D09D4E3':"Les articles sont au fond.",
'D09D508':"Bienvenue ! Que vous faut-il ?",
'D09D51B':"Enfin, j'aimerais le dire... Mais les monstres pullulent et les marchandises se font rares.",
'D09D551':"Les articles sont si rares que les prix ont doublé. Désolé !",
}
notes={
'D09D292':'JP reproche entrée sans permission, aucune mention clients dérangés.',
'D09D2C8':'JP payer d’abord au1階 rez-de-chaussée français.',
'D09D37A':'JP fournisseur victime monstre やられた, pas forcément capturé.',
'D09D416':'Commande article EN163A conservée ; JP1639 différent à analyser en scène avant changer référence. Taille du nom natif prise en compte.',
'D09D51B':'Suite09D508 formule interrompue ; pénurie due aux monstres.'}
base=base[:a]+'rows='+repr(rows)+'\n'+base[b:];a=base.index('notes=');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'notes='+repr(notes)+'\n'+base[b:]
base=base.replace('batch58','batch59').replace('dialogue_batch_accueil_auberge','dialogue_batch_commercants')
Path('work/translate_dialogues59.py').write_text(base,encoding='utf-8')
