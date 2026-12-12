from pathlib import Path
base=Path('work/translate_dialogues54.py').read_text(encoding='utf-8-sig');a=base.index('rows=');b=base.index("f=r/'projet_fr.json'",a)
rows={
'D05F880':"La forêt des Chats ? Il existait un baume pour survivre aux fleurs carnivores.",
'D05F8A7':"Autrefois, tout le monde avait ce baume. Mais les jeunes d'aujourd'hui n'en ont sans doute plus.",
'D05F8D6':"C'est fichu ! Tsunamis, séismes... Rien de bon !",
'D05F8FA':"La mer a retrouvé son bleu et la terre est en paix. Quel bonheur... Ça donne envie de boire !",
'D05F95B':"J'ai entendu dire que beaucoup de gens s'entraînent au mont Abnoba.",
'D05F985':"Depuis que la mer s'est déchaînée, mon mari ne fait que boire...",
'D05F9A1':"Ces séismes à répétition... J'ai tellement peur...",
'D05F9C3':"La forêt des Chats, à l'ouest ? Les fleurs carnivores bloquent l'accès. Dommage : on y trouve plein de grenouilles et de fruits !",
'D05FA07':"La nuit, des cris de dinosaure m'empêchent de dormir. Quelle peur...",
'D05FA37':"Quoi qu'il arrive, mon mari ne fait que boire ! Pfff !",
'D05FA9D':"Vous ne passerez pas sans la permission du roi.",
'D05FAEE':"Ceux qui sont partis dans les collines vont-ils bien ? Je m'inquiète... Miam, miam.",
'D05FB39':"Des monstres partout, et le roi veut envahir Tohto ! Même avec plusieurs vies, je n'en aurais pas assez...",
'D05FB7C':"Le prince est mort, et les guerres de conquête se multiplient. Que de soucis... Miam, miam.",
'D05FBDA':"Pardon, j'étais dans la lune.",
'D05FBFF':"Hahaha !",
'D05FC08':"Hahaha ! Hihihi ! Une bestiole est entrée dans mon armure ! Sous mon bras... Ah, non ! Pas par là !",
'D05FC4E':"Hihihi ! Je n'en peux plus !",
'D05FC6E':"Des marchands s'infiltrent ici. Par où entrent-ils donc ? Quel ennui...",
'D05FCAB':"Même pour dormir, je garde mon armure ! Un vrai soldat !",
}
notes={
'D05F880':'JP remède qui protège si avalé par fleur, harmonisé baume glissant des autres scènes, pas simple avertissement.',
'D05F8A7':'JP anciens possédaient tous ce remède contrairement aux jeunes ; pas personne voyageait entre plantes.',
'D05F8FA':'JP paix donne envie de boire, pas abandon alcool anglais.',
'D05F9C3':'JP grenouilles ET fruits, pas uniquement grosses grenouilles.',
'D05FA07':'JP cris comme dinosaure 恐竜 et peur empêchant dormir, pas identifiés comme baleine.',
'D05FA37':'JP mari boit quoi qu’il arrive, inverse anglais abstinence.',
'D05FAEE':'JP inquiétude pour ceux partis dans arrière-montagne, pas rumeur folie.',
'D05FB39':'JP invasion pays Tohto explicitement, nom harmonisé.',
'D05FB7C':'JP mort prince et guerres expansion territoriale, aucune mention état de reine.',
'D05FC6E':'JP marchands qui s’infiltrent, pas vieux marchand unique disparu.',
'D05FCAB':'JP fierté soldat garde armure même dormant, pas plainte douleur.'}
base=base[:a]+'rows='+repr(rows)+'\n'+base[b:];a=base.index('notes=');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'notes='+repr(notes)+'\n'+base[b:]
base=base.replace('batch54','batch55').replace('dialogue_batch_revelation_fee','dialogue_batch_habitants_gardes')
Path('work/translate_dialogues55.py').write_text(base,encoding='utf-8')
