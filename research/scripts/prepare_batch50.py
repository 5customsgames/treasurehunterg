from pathlib import Path
base=Path('work/translate_dialogues49.py').read_text(encoding='utf-8-sig');a=base.index('rows=');b=base.index("f=r/'projet_fr.json'",a)
rows={
'D1B73E5':"<F8:1A00>Sac trouvé.",
'D1C6E7F':"Rassure-toi. Nous n'allons pas le détruire !",
'D1C6E96':"Nous allons refaire ce monde. Le détruire une fois pour le reconstruire.",
'D1C6ED4':"Le sceau !!",
'D1C6EFC':"Tombe à terre !",
'D1C6F19':"Plus qu'une...",
'D1C6F2A':"Seigneur des ténèbres !",
'D1C6F43':"Fenrir, toujours rien ? Et la dernière fée ?",
'D1C6F67':"Inutile de ramener les Gardiens ! Il suffit de sceller la dernière fée...",
'D1C6F91':"Alors Jormungand, le Serpent-Monde, renaîtra pleinement, et les ténèbres régneront !",
'D1C6FCF':"Vite, vite ! Amenez-la !",
'D1C73AF':"Pourquoi... Pourquoi faut-il détruire le monde !?",
'D1C7825':"Rassurez-vous, Seigneur. J'ai envoyé quelqu'un piloter le colosse...",
'D1C784A':"Nous ramènerons vite la fée et le Gardien.",
'D1C787A':"À vos ordres.",
'D1C788A':"Pour le nouveau monde du Seigneur des ténèbres. Et pour son amour.",
'D1C7A93':"Tu as échoué, on dirait.",
'D1C7AB0':"Tu veux me décevoir ?",
'D1C7ACB':"Quand ce vieux monde périra-t-il ?",
'D1C7B07':"À ceux qui me déçoivent...",
'D1C7B18':"j'accorderai la mort.",
'D1C7B4B':"Pardonnez-moi, Seigneur.",
'D1C7B68':"N-non ! Sans votre amour, Seigneur des ténèbres, je ne peux plus vivre !",
'D1C7B94':"Voilà pourquoi mon corps tremble sans arrêt.",
}
notes={
'D1B73E5':'JP 金袋 bourse/sac d’argent ; libellé court pour cadre anglais.',
'D1C6E96':'JP détruire une fois puis reconstruire, pas restaurer gentiment le monde ; glyphes134度307破34A壊 lus directement police.',
'D1C6F91':'JP résurrection complète de Jormungand Serpent-Monde B100, pas Bone Dino.',
'D1C7825':'JP envoyé pilote du colosse ; glyphe34B操 confirmé dans police, ordre anglais différent écarté.',
'D1C784A':'JP ramener fée ET Gardien, pas chercher seulement dernier Gardien.',
'D1C7AB0':'JP 失望 décevoir, pas désespérer ; E9失138望 lus police.',
'D1C7ACB':'JP demande quand ancien monde sera détruit, pas ordre d’y aller.',
'D1C7B07':'Phrase JP mort aux décevants répartie sur deux cadres anglais avec1C7B18.',
'D1C7B18':'Suite du cadre1C7B07 ; JP phrase entière correspond au premier segment.',
'D1C7B68':'JP supplie ne pouvoir vivre sans amour du maître ; EN naissance après mort non retenue.',
'D1C7B94':'JP corps tremble sans arrêt ; aucune joie affirmée contrairement à EN.199体 lu police.'}
base=base[:a]+'rows='+repr(rows)+'\n'+base[b:];a=base.index('notes=');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'notes='+repr(notes)+'\n'+base[b:]
base=base.replace('batch49','batch50').replace('dialogue_batch_statue_auberge','dialogue_batch_seigneur_tenebres')
Path('work/translate_dialogues50.py').write_text(base,encoding='utf-8')
