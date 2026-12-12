from pathlib import Path
base=Path('work/translate_dialogues55.py').read_text(encoding='utf-8-sig');a=base.index('rows=');b=base.index("f=r/'projet_fr.json'",a)
rows={
'D05FCD2':"Mais j'ai mal partout...",
'D05FCF1':"En combat, réfléchis ! Fais lancer les potions par ceux qui sont loin de l'ennemi : ils dépenseront peu d'ACT.",
'D05FD34':"Bêê ? Je ne vous connais pas.",
'D05FD51':"Cot-cot ! Qui es-tu ?",
'D05FD6F':"Des monstres bizarres apparaissent même ici, maintenant. Quel ennui !",
'D05FD9D':"Des inconnus, miaou ! Vous n'êtes pas d'Atlantis.",
'D05FDC4':"Hiii ! Bienvenue ! On vous attendait ! Hiii !",
'D05FDEF':"Quel souci ! Quel souci ! Sans raison précise, mais que de soucis !",
'D05FE23':"Youpi ! Le secret pour vivre vieux ? La distorsion du temps ! Hiii !",
'D05FE4F':"Vous venez de la surface, miaou ? C'est rare ! Le message de la jeune fille ailée vous est parvenu ?",
'D05FE8F':"Depuis qu'elle connaît le péril, la jeune fille ailée envoie des messages à la surface. Ils passaient mal, miaou.",
'D05FED6':"Les gens de la surface ont tant de choses que leur coeur n'a plus de place, miaou.",
'D05FF19':"Hiii ! Restons joyeux ! Tout finira par s'arranger !",
'D05FF45':"Y a-t-il aussi, à la surface, des animaux qui parlent après avoir fusionné par le phénomène Hilhaide ? Hiii !",
'D05FF84':"Vivre sans fin dans cet espace incompréhensible... Tu ne peux pas savoir comme c'est dur ! Bêê !",
'D05FFBF':"Nous avons troublé le flux de la terre à notre profit. Voilà notre punition, miaou.",
'D094FD4':"Mon frère ! Pardonnez-moi de mourir avant vouuus !",
'D094FFE':"Mon frère ! Je viens vous rejoindreee !",
'D095428':"Je suis fichuuu !",
'D0954AD':"Mes sbires anéantis ! Impardonnable ! Je vais vous envoyer au royaume des morts !",
}
notes={
'D05FCD2':'JP douleur malgré fierté du soldat précédent, chute de la plaisanterie conservée.',
'D05FCF1':'JP économie ACT en faisant lancer potion au combattant loin ennemi ; EN conseil EXP incompatible écarté.',
'D05FE4F':'JP message reçu de jeune fille ailée, pas nécessairement convocation.',
'D05FE8F':'JP connaît péril surface, envoie messages difficilement transmis ; EN rencontre/item écarté.',
'D05FED6':'JP coeur sans余裕 espace/disponibilité car entourés objets ; pas cadeau spécial offert.382余383裕 lus police.',
'D05FF19':'JP bruit joyeux aide à arranger situation, aucune saison mentionnée.',
'D05FF45':'JP question animaux fusionnés parlant aussi en surface ;18E合 lu police, Hilhaide harmonisé.',
'D094FD4':'JP demande pardon de mourir avant frère, pas demande de sauvetage.',
'D094FFE':'JP rejoint frère dans mort, pas appel au secours.',
'D0954AD':'JP sbires, pas amis ; menace royaume des morts conservée.'}
base=base[:a]+'rows='+repr(rows)+'\n'+base[b:];a=base.index('notes=');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'notes='+repr(notes)+'\n'+base[b:]
base=base.replace('batch55','batch56').replace('dialogue_batch_habitants_gardes','dialogue_batch_atlantis')
Path('work/translate_dialogues56.py').write_text(base,encoding='utf-8')
