from pathlib import Path
base=Path('work/translate_dialogues57.py').read_text(encoding='utf-8-sig');a=base.index('rows=');b=base.index("f=r/'projet_fr.json'",a)
rows={
'D09BF96':"Bienvenue dans notre petit village de Ravi. Reposez-vous bien.",
'D09BFDD':"Ce n'est pas une auberge, mais vous pouvez passer la nuit ici.",
'D09C060':"Vous n'avez pas assez d'argent.",
'D09C074':"Hmm... Sans assez d'argent, ça va être difficile...",
'D09C0C8':"Tu peux dormir dans le lit.",
'D09C0DC':"La chambre est au fond. Reposez-vous bien.",
'D09C0FD':"Votre chambre est au premier étage. Reposez-vous bien.",
'D09C11E':"Pardon, c'est un peu étroit. Vous pouvez dormir par là ?",
'D09C161':"Vous êtes bien reposés ? Bonne route !",
'D09C188':"Tu as l'air en forme !",
'D09C19A':"Bonjour ! Bon courage pour la journée !",
'D09C1F6':"Un instant, je vous prie.",
'D09C20D':"Pour dormir, voyez au comptoir.",
'D09C230':"Hé ! Il faut payer !",
'D09C292':"Vous ne vous reposez pas ? Nos lits sont si moelleux ! Restez donc dormir ici.",
}
notes={
'D09C0DC':'JP chambre au fond, précision conservée.',
'D09C0FD':'JP2階 premier étage français au-dessus rez-de-chaussée.',
'D09C161':'JP souhaite bon départ, pas nécessairement invitation revenir.',
'D09C20D':'JP demande de passer au comptoir pour séjour ; pas directement réclame paiement.'}
base=base[:a]+'rows='+repr(rows)+'\n'+base[b:];a=base.index('notes=');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'notes='+repr(notes)+'\n'+base[b:]
base=base.replace('batch57','batch58').replace('dialogue_batch_affront_auberge','dialogue_batch_accueil_auberge')
Path('work/translate_dialogues58.py').write_text(base,encoding='utf-8')
