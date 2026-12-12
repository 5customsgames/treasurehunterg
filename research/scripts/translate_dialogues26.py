import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D0FD3F1':"... Pardonnez-moi.",
'D0FD3FF':"Pour garder un seul secret, je sacrifie peut-être tant de choses... Mais...",
'D0FD44B':"Ouah ! Mes oreilles se bouchent ! Mes oreilleilleilles !",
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
'D0FD8A6':"Sans vous vaincre, je ne peux retourner auprès du roi démon.",
'D0FD8D5':"Les êtres du passé sont voués à périr. Accomplissez donc votre destin !",
'D0FDA06':"Le cinquième cristal...",
'D0FDA1C':"Si les six fées sont scellées dans les cristaux, le Serpent-Monde renaîtra...",
'D0FDA47':"Vite ! Libérez les cristaux !",
'D0FDF89':"C'est l'Arbre-Monde ?",
'D0FDF95':"Oui.",
'D0FE39F':"J'augmente votre niveau de SP.",
'D0FE3BD':"C'est bien peu, mais c'est tout ce que je peux faire pour vous...",
'D0FE3DF':"Revenez quand vous aurez gagné un niveau. J'augmenterai votre niveau de SP.",
'D0FE418':"Les monstres empêchent d'étudier la pyramide. Ils ont déjà fait tant de victimes...",
'D0FE44B':"Q-quelle catastrophe... Impossible de poursuivre les recherches...",
'D0FE46D':"On ne peut plus rien étudier. Rester ici est inutile, mais...",
'D0FE4A3':"Cette pierre gravée de caractères énochiens vient de la pyramide. Elle a peut-être un lien avec Atlantis.",
'D0FE4D7':"Oh ! Vous êtes donc <F8:0C00> et <F8:0C01>...",
'D0FE4F0':"C'est votre père qui avait découvert la pyramide d'ici. Mais elle s'est effondrée...",
'D0FE52E':"Quelqu'un disait que la pyramide était une fiente d'oiseau géant !",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch26.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D0FD3FF':'JP doute de sacrifier trop de choses pour garder un secret ; modalité conservée.',
'D0FD7F8':'旧 : vieux monde à transformer, pas restaurer une gloire passée.',
'D0FD8D5':'旧き者 : êtres de l’ancien monde destinés à périr, pas impossibilité symétrique de survivre ensemble.',
'D0FDA06':'JP cinquième cristal précisément, pas un cristal de plus.',
'D0FDA1C':'Contexte JP six fées, pas six Gardiens ; Serpent-Monde harmonisé avec Jormungand.',
'D0FE418':'JP des victimes ont déjà péri ; pas simple impossibilité des fouilles.',
'D0FE4A3':'JP pierre inscrite et lien possible avec Atlantis, pas consensus sur l’origine de la langue.',
'D0FE4F0':'JP pyramide déjà effondrée, pas effondrement en cours.',
'D0FE52E':'JP quelqu’un affirme que la pyramide EST une fiente géante, pas découverte de déjections à l’intérieur.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_arbre_pyramide.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
