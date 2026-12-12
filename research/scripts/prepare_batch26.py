import json
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');f=r/'jp_characters.json';d=json.loads(f.read_text(encoding='utf-8'));chars={'2FE':'旧','152':'運','2D9':'活'}
for k,v in chars.items():assert d['characters'].get(k,v)==v,(k,d['characters'].get(k))
d['characters'].update(chars);f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');f=r/'projet_fr.json';p=json.loads(f.read_text(encoding='utf-8'))
for x in p['entries']+p['assets']:
 for k,v in chars.items():x['japanese']=x.get('japanese','').replace('<J:'+k+'>',v)
f.write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
base=Path('work/translate_dialogues25.py').read_text(encoding='utf-8');a=base.index('rows={');b=base.index("f=r/'projet_fr.json'",a)
rows='''rows={
'D0FD3F1':"... Pardonnez-moi.",
'D0FD3FF':"Pour garder un seul secret, je sacrifie peut-être tant de choses... Mais...",
'D0FD44B':"Ouah ! Mes oreilles sont bizarres ! Elles se bouchent ! Mes oreilleilleilles !",
'D0FD47F':"Avale ta salive, ça passera.",
'D0FD4AE':"Ah ! C'est vrai !",
'D0FD4CD':"Ah ! Ça recommence ! Mes oreilles !",
'D0FD7D5':"Jadis, le tsunami de Hilhaide a changé notre monde.",
'D0FD7F8':"Cette fois, le roi démon va transformer ce vieux monde !",
'D0FD821':"Frérot, ce drôle de type se met à marmonner tout seul !",
'D0FD847':"Tu peux jouer les enfants, tu ne me tromperas pas !",
'D0FD866':"C'est un ménestrel, peut-être ?",
'D0FD87A':"Oukikikiii !",
'D0FD886':"Il dit que c'est un serviteur du roi démon.",
'D0FD8A6':"Si je ne vous bats pas ici, je ne pourrai retourner auprès du roi démon.",
'D0FD8D5':"Les êtres du passé sont voués à périr. Accomplissez donc votre destin !",
'D0FDA06':"Le cinquième cristal...",
'D0FDA1C':"Si les six fées sont scellées dans les cristaux, le Serpent-Monde renaîtra...",
'D0FDA47':"Vite ! Brisez le sceau des cristaux ! Vite !",
'D0FDF89':"C'est l'Arbre-Monde ?",
'D0FDF95':"Oui.",
'D0FE39F':"Je vais augmenter votre niveau de SP.",
'D0FE3BD':"C'est bien peu, mais c'est tout ce que je peux faire pour vous...",
'D0FE3DF':"Revenez quand vous aurez gagné un niveau. J'augmenterai votre niveau de SP.",
'D0FE418':"Je voulais étudier la pyramide. Impossible d'entrer à cause des monstres. Combien de victimes ont-ils déjà faites...",
'D0FE44B':"Q-quelle catastrophe... Impossible de poursuivre les recherches...",
'D0FE46D':"On ne peut plus rien étudier. Rester ici est inutile, mais...",
'D0FE4A3':"Cette pierre gravée de caractères énochiens vient de la pyramide. Elle a peut-être un lien avec Atlantis.",
'D0FE4D7':"Oh ! Vous êtes donc <F8:0C00> et <F8:0C01>...",
'D0FE4F0':"C'est votre père qui avait découvert la pyramide d'ici. Mais elle s'est effondrée...",
'D0FE52E':"Quelqu'un disait que la pyramide était une fiente d'oiseau géant !",
}
'''
base=base[:a]+rows+base[b:];a=base.index('notes={');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'''notes={
'D0FD3FF':'JP doute de sacrifier trop de choses pour garder un secret ; modalité conservée.',
'D0FD7F8':'旧 : vieux monde à transformer, pas restaurer une gloire passée.',
'D0FD8D5':'旧き者 : êtres de l’ancien monde destinés à périr, pas impossibilité symétrique de survivre ensemble.',
'D0FDA06':'JP cinquième cristal précisément, pas un cristal de plus.',
'D0FDA1C':'Contexte JP six fées, pas six Gardiens ; Serpent-Monde harmonisé avec Jormungand.',
'D0FE418':'JP des victimes ont déjà péri ; pas simple impossibilité des fouilles.',
'D0FE4A3':'JP pierre inscrite et lien possible avec Atlantis, pas consensus sur l’origine de la langue.',
'D0FE4F0':'JP pyramide déjà effondrée, pas effondrement en cours.',
'D0FE52E':'JP quelqu’un affirme que la pyramide EST une fiente géante, pas découverte de déjections à l’intérieur.'}
'''+base[b:];base=base.replace('batch25','batch26').replace('dialogue_batch_adieux_arbre','dialogue_batch_arbre_pyramide');Path('work/translate_dialogues26.py').write_text(base,encoding='utf-8')
