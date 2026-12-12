import json,sys,shutil
from pathlib import Path
root=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(root.resolve()))
import thg_codec as c,thg_project as p
rows={
'D0A3014':"Mon charme, ce sont mes fossettes. Tu peux m'appeler M. Fossette !",
'D0A3044':"Tant pis. J'explique quand même.",
'D0A30C0':"La résistance protège du poison, des illusions, de la confusion et du sommeil. Plus elle est faible, plus on y est vulnérable.",
'D0A30F8':"Il existe aussi des faiblesses au feu, à la glace, à la foudre et aux attaques physiques.",
'D0A311E':"Attention à ces faiblesses !",
'D0A3125':"Si l'ennemi les exploite, tu subiras de gros dégâts !",
'D0A3174':"Bien ! Approchez !",
'D0A31A1':"Tu reprends tes esprits ? Bien ! Attaque encore !",
'D0A31D5':"Vous avez bien travaillé, tous les deux. <F8:0C00> reçoit <F8:1660>.",
'D0A320F':"Ah, mais vos sacs sont pleins. Je vais plutôt vous donner un bon conseil.",
'D0A323A':"Les graines améliorent vos capacités. Mangez-les dès que vous en trouvez.",
'D0A325F':"Mais évitez les graines explosives. Elles sont dangereuses à manger !",
'D0A3281':"<F8:1693> pour <F8:0C01>.",
'D0A32A3':"Pour utiliser une technique, faites comme ceci... Hop ! Voilà !",
'D0A32E1':"Et maintenant... Approchez un peu.",
'D0A3300':"Voici <F8:1693>.",
'D0A330E':"C'est difficile. Vous n'y arriverez pas tout de suite, mais à force d'essayer, vous finirez par y arriver.",
'D0A3348':"J'ai réussi !",
'D0A3358':"Ha ha ! Ça ne s'apprend pas si vite ! Il ne faut pas mentir !",
'D0A33AD':"T-tu m'as bien surpris !",
'D0A33CC':"Bravo !",
'D0A3461':"Ici, on ne s'entraîne plus.",
'D0A3480':"Maintenant, tout le monde vient ici pour ne rien faire.",
'D0A34B0':"Bêêê...",
'D0A34C9':"Pfff...",
'D0A34DE':"Mouaah...",
'D0A34F4':"Beeuuh...",
'D0A350B':"Ici, nous pratiquons un art supérieur : ne rien faire.",
'D0A353E':"Zzz...",
'D0A3559':"Bêêê...",
'D0A3583':"J'ai construit une maison. Même si la tempête revient, je serai à l'abri.",
'D0A35B2':"On a rebâti la maison où tout le monde dort. Maintenant, à l'usine !",
'D0A35E7':"Nous sommes venus aider à reconstruire Rouen.",
'D0A360E':"J'aimerais planter plein de graines pour que la ville soit bien verte.",
'D0A3648':"J'ai trouvé ça dans une pièce en reconstruisant la maison.",
'D0A3667':"Quelqu'un a dû l'oublier, mais personne n'est venu le réclamer.",
'D0A36B0':"Une montre obtenue.",
'D0A36D1':"Q-qu'est-ce qui s'est passé ?",
'D0A36EF':"À qui appartient-elle ?",
'D0A3703':"Que de choses étranges...",
'D0A3730':"Elle disparaît !",
'D0A3745':"C'était la montre de Papi ?",
'D0A3773':"Frérot ! La montre !",
'D0A3789':"Quand tu l'as prise, elle a disparu tout doucement...",
'D0A37BF':"Oui, sûrement !",
'D0A37EE':"On vend des armes et des armures à Sebia, la ville voisine.",
'D0A3810':"Mora habite à l'ouest, Habalt à l'est. Mais vous le savez déjà !",
'D0A3832':"On vous apprendra à combattre à la salle d'entraînement.",
'D0A3851':"Avec tous ces dangers, vous devriez y aller. C'est à côté de chez Mail.",
'D0A38C0':"Alors ? Comment ça s'est passé ?",
'D0A38CF':"Papa était là, mais y avait des types bizarres, puis BOUM ! Il est monté dans l'Oiseau de fer...",
'D0A3900':"Et puis, ça a explosé...",
'D0A390B':"Pourvu que Papa aille bien... Pourvu que Papa aille bien...",
'D0A3931':"Je ne comprends pas tout... Il y a eu une explosion ? C'était ce grand bruit ?",
'D0A3960':"Tout à fait.",
'D0A396C':"QUOI !? Je vais voir ça !",
'D0A3A38':"Ah ! Vous m'avez fait peur ! Je vous ai déjà dit de frapper avant d'entrer !",
'D0A3A6A':"Frappez avant d'entrer !",
'D0A3A80':"Donnez quelques coups à la porte. Compris ?",
'D0A3AA4':"Mon mari est mort il y a trois ans... J'ai toujours ce grand vide dans le cœur...",
'D0A3AE1':"Mon mari était luthier. En trente ans de travail, seul son tout dernier violon l'a satisfait...",
'D0A3B23':"Mon mari fabriquait des violons. Mais il n'était jamais satisfait du résultat.",
'D0A3B67':"Il faut frapper avant d'entrer ! Je vous le disais déjà autrefois. Vous ne changez pas !",
'D0A3B98':"Il s'en est passé, des choses... Mais je suis heureuse de vivre entourée de gens si chaleureux...",
'D0A3BE6':"Vous avez arraché toutes les mauvaises herbes ! Voici votre récompense.",
'D0A3C46':"Je sais ce que vous pensez : Seulement 20 Giv ! N'oubliez pas d'être reconnaissants !",
'D0A3C8B':"Qui rit d'un Giv finira par en pleurer !",
'D0A3CB7':"À votre insistance !",
'D0A3CD8':"Merci pour tout !",
'D0A3D25':"Tu sais qu'en tapant sur une commode, on trouve parfois des objets ?",
}
# Commands retain the order of the English stream used by the existing engine.
rows['D0A31D5']="Vous avez bien travaillé, tous les deux. Voici <F8:1660> pour <F8:0C00>."
rows['D0A3281']="<F8:1693> pour <F8:0C01>."
file=root/'projet_fr.json';project=json.loads(file.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom)
byid={r['id']:r for r in project['entries']}
def wrap(text):
 lines=['']
 for word in text.split():
  attempt=(lines[-1]+' '+word).strip();width=p.encoded_widths(c.encode(attempt),rom,font)[0]
  if width>(216 if len(lines)==1 else 224) and lines[-1]:lines.append(word)
  else:lines[-1]=attempt
 return '\n'.join(lines)
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=wrap(text)
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' | '+repr(row['french']))
if errors:
 print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(file,'work/projet_fr_before_dialogue_batch2.json')
for ident,text in rows.items():
 row=byid[ident];assert not row['french'],ident
 row.update(french=wrap(text),status='draft')
 row['note']+=' Brouillon confronté au japonais ; mise en lignes adaptée au cadre anglais existant. Contexte visuel à relire.'
notes={
'D0A3014':'エクボ désigne les fossettes ; le surnom anglais Tenzu est remplacé par M. Fossette.',
'D0A30F8':'JP : feu, glace, foudre, attaques physiques ; pas terre. Deux pages anglaises conservées sans ajouter un exemple inventé.',
'D0A3125':'JP : exploiter une faiblesse augmente les dégâts subis, formulation défensive.',
'D0A325F':'Le marqueur japonais F8:1665 identifie la graine explosive (objet I100). La version anglaise a figé le nom ; commande non restaurée ici.',
'D0A32A3':'とくぎ : technique, et non équipement.',
'D0A3480':'JP : lieu où l’on vient rester hébété ; aucune histoire de popularité excessive.',
'D0A3851':'JP : aller à la salle d’entraînement à côté de chez Mail ; ne pas quitter la ville comme pourrait le suggérer l’anglais.',
'D0A3D25':'タンス : commode, et non coffre au trésor.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
file.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
Path('work/dialogue_batch_rouen2.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(len(rows),'répliques ajoutées')
