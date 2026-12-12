from pathlib import Path
base=Path('work/translate_dialogues60.py').read_text(encoding='utf-8-sig');a=base.index('rows=');b=base.index("f=r/'projet_fr.json'",a)
rows={
'D09D926':"Vous portez déjà trop d'objets.",
'D09D944':"Pas assez d'argent. Je reprends les articles.",
'D09D960':"Pas assez d'argent. Je vais tout reprendre.",
'D09D98B':"Alors, je reprends l'article.",
'D09D9A8':"Alors, je reprends l'article.",
'D09D9D5':"Pour vous remercier d'avoir chassé les rats, je vous fais un prix !",
'D09DA33':"Tadaaa ! Tatatataaa !",
'D09DA48':"Notre 100e client !",
'D09DA64':"Tous vos articles sont gratuits ! Félicitations !",
'D09DC7B':"Hé ! Un instant !",
'D09DC8D':"Il faut payer, voyons !",
'D09E046':"Je ne suis pas encore prêtre. Je le deviendrai à la prochaine cérémonie. Que désirez-vous ?",
'D09E12E':"Pas assez d'argent. Qui ne le dépense pas à bon escient ne recevra pas la grâce divine.",
'D09E172':"Fermez les yeux.",
'D09E1F5':"Dieu pleure. Sans une riche expérience, nul ne peut augmenter ses SP.",
'D09E229':"Voici vos 50 Giv. Dieu est bon.",
'D09E257':"SP de <F8:0E> : +<F8:0401CE0370>.",
'D09E278':"<F8:0E> manque d'entraînement.",
'D09E28A':"L'avidité est bien triste.",
'D09E2A4':"Gloire aux hommes, à la terre et aux esprits divins.",
}
notes={
'D09DA48':'100e client, chiffre promotion conservé.',
'D09E046':'JP question complète Que désirez-vous malgré EN tronqué.',
'D09E229':'Remboursement50Giv conservé.',
'D09E257':'SP et commandes personnage/valeur exactement conservées.',
'D09E2A4':'JP 神霊 esprits divins, ne pas imposer expression chrétienne Saint-Esprit.'}
base=base[:a]+'rows='+repr(rows)+'\n'+base[b:];a=base.index('notes=');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'notes='+repr(notes)+'\n'+base[b:]
base=base.replace('batch60','batch61').replace('dialogue_batch_commerce_recompenses','dialogue_batch_commerce_pretre')
Path('work/translate_dialogues61.py').write_text(base,encoding='utf-8')
