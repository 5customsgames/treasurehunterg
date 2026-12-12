from pathlib import Path
base=Path('work/translate_dialogues27.py').read_text(encoding='utf-8');a=base.index('rows={');b=base.index("f=r/'projet_fr.json'",a)
rows='''rows={
'D0FF57B':"Ces sept Ooparts sont décrits dans mon carnet.",
'D0FF59A':"À l'époque, je ne songeais pas à visiter cet Arbre-Monde si paisible et si tranquille.",
'D0FF5CB':"Je ne prenais donc pas les Ooparts sans raison.",
'D0FF5F0':"Mais j'ai reçu en rêve un message de la jeune fille ailée !",
'D0FF626':"Elle me disait d'aller à l'Arbre-Monde pour sauver le monde.",
'D0FF648':"J'avais trouvé l'antique Oiseau de fer. Je comptais l'utiliser pour chercher les Ooparts, mais...",
'D0FF688':"Je vois. À cause d'eux, l'Oiseau de fer a été pulvérisé et j'ai été gravement blessé.",
'D0FF6A9':"Avec <F8:1689>, on peut faire voler l'Oiseau de fer !",
'D0FF6C6':"Si Hello l'a réparé, du moins.",
'D0FF6DF':"Vraiment !? Alors, vite, à la tour de Babel !",
'D0FF71D':"Il se dit chasseur de trésors, mais ce n'est qu'un voleur.",
'D0FF744':"Aucune règle ne l'arrête. Un individu odieux et sans scrupules !",
'D0FF76A':"Ne vous en souciez pas ! Pas le temps pour ça ! On retourne à la tour de Babel !",
'D0FF819':"Et toi, Papa !?",
'D0FF82F':"Attends, Papa ! Ne décide pas de tout sans nous ! Explique-nous !",
'D0FF869':"On t'a vu monter dans l'Oiseau de fer. C'est un certain Hel qui a posé la bombe.",
'D0FF8A5':"Une lettre ?",
'D0FF8E9':"Un duel ! Aujourd'hui sera ton dernier jour !",
'D0FF936':"Cette tortue me poursuit parce qu'elle me confond avec lui ? Misère...",
'D0FF99E':"Ah ! Hello disait qu'il l'avait réparé !",
'D0FF9CB':"Quoi ? Lis-la !",
'D0FF9E1':"Toi, c'est G. <F8:0C00> !",
'D0FF9FE':"Nous aussi, il nous a attaqués ! Il se disait le bébé revenu de l'enfer !",
'D0FFAB7':"Tiens, c'est pour toi ! Lis-le bien ! Ne le jette surtout pas avant de l'avoir lu !",
'D0FFAE3':"Maintenant que je suis résolu, je suis redoutable !",
'D0FFC5D':"Quel plaisir de se réveiller chez soi !",
'D0FFC85':"<F8:0C03> n'est pas là non plus...",
}
'''
base=base[:a]+rows+base[b:];a=base.index('notes={');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'''notes={
'D0FF59A':'JP ne souhaitait pas aller dans un lieu aussi paisible ; anglais inverse son intention.',
'D0FF5CB':'JP ne prélevait PAS inconsidérément les Ooparts, à l’inverse de la recherche anglaise.',
'D0FF626':'JP aller à l’Arbre-Monde pour sauver le monde, pas seulement sauver l’arbre.',
'D0FF688':'JP les adversaires ont causé destruction et blessures, lien causal conservé.',
'D0FF6A9':'JP peut voler avec la plume, condition positive et non constat d’échec.',
'D0FF9E1':'JP G. suivi du nom dynamique du héros, pas suffixe -G. Contrôle EN existant conservé.',
'D0FFAE3':'JP affirme être redoutable après avoir pris sa résolution, pas être lui-même effrayé.',
'D0FFC5D':'JP plaisir du réveil chez soi, pas question adressée à un dormeur.'}
'''+base[b:];base=base.replace('batch27','batch28').replace('dialogue_batch_gravite_brown','dialogue_batch_brown_ooparts');Path('work/translate_dialogues28.py').write_text(base,encoding='utf-8')
