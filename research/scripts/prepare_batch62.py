from pathlib import Path
base=Path('work/translate_dialogues61.py').read_text(encoding='utf-8-sig');a=base.index('rows=');b=base.index("f=r/'projet_fr.json'",a)
rows={
'D09E38E':"Entrez donc.",
'D09E4C1':"Trouvé : <F8:18>.\nMais vos poches sont pleines.",
'D09ECBD':"Ma Marilyn s'est perdue dans la forêt.",
'D09ECD6':"Marilyn ?",
'D09ED34':"Si un monstre arrive, je m'enfuis !",
'D09ED74':"Ah ! Ma Marilyn !",
'D09ED8F':"Merci ! Voici une Poupée joyeuse pour te remercier.",
'D09EDAF':"Quand tu es fatigué, regarde son sourire. Ça te redonne la forme !",
'D09EDE0':"Merci.",
'D09EDEB':"Je vais encore chercher Marilyn dans cette forêt un moment.",
'D09EE2C':"Moi aussi, je suis perdu ici... Pauvre de moi...",
'D09EE52':"Marilyn n'est pas ici, on dirait...",
'D09EEED':"Je viens chasser Voltgoose.",
'D09EF09':"Il aurait amassé un tas de Giv. Je vais faire fortune !",
'D09EF73':"Oh ! Vous avez vaincu le monstre ! Je vais prendre 3000 Giv.",
'D09EF9A':"Évidemment ! C'est moi qui vous ai renseignés !",
'D09F035':"Ô brave héros ! Vous m'avez sauvée !",
'D09F053':"Qui est cette femme à côté ? Que fais-tu avec mon héros ?",
'D09F08A':"Et même un singe ! Oukiii ! Non, non !",
'D09F0AA':"Ces gens-là ne sont pas mes héros ! Pfff !",
'D09F181':"Hahaha ! Fuir ne servira à rien !",
'D09F19B':"<F8:0C00> ! Tu vas mourir !",
'D09F1B9':"Je vais venger mon père !",
'D09F1E7':"Encore un drôle de type...",
'D09F202':"Mais de quoi tu parles !? Je n'ai rien fait, moi !",
}
notes={
'D09E4C1':'F8:18 largeur native encore à analyser ; ligne dédiée courte pour nom variable, aucun contrôle modifié.',
'D09ED8F':'Poupée joyeuse harmonisée I117.',
'D09EDEB':'JP continue chercher encore, pas seulement envisage aller forêt.',
'D09EEED':'JP Voltgoose harmonisé B050, pas loup-garou.',
'D09EF73':'JP locuteur prend3000Giv, pas récompense donnée héros contrairement EN. Transaction réelle à vérifier.',
'D09F1B9':'20C父 lu directement police, père confirmé ;神父 même glyphe signifie prêtre dans autre scène.',
'D09F202':'JP 身におぼえない nie avoir commis le fait reproché, pas incapacité apprendre.'}
base=base[:a]+'rows='+repr(rows)+'\n'+base[b:];a=base.index('notes=');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'notes='+repr(notes)+'\n'+base[b:]
base=base.replace('batch61','batch62').replace('dialogue_batch_commerce_pretre','dialogue_batch_marilyn_voltgoose')
Path('work/translate_dialogues62.py').write_text(base,encoding='utf-8')
