import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D0A5217':'Oukikii...',
'D0A522F':'Ouki oukikii.',
'D0A523D':"Il dit de le suivre.",
'D0A5255':'<F8:0C02> comprend <F8:0C03> !?',
'D0A5276':"C'est génial !",
'D0A5F83':'Pas de réponse...',
'D0A6230':'Des rats ! Au secours !',
'D0A6246':"Vous avez chassé les rats ? Quel soulagement ! Merci !",
'D0A6271':"C'est pour vous remercier.",
'D0A6295':"Ce petit singe a sauvé Mail ? Il est formidable !",
'D0A62BC':"Mail reprend un peu courage.",
'D0A62D5':"Un garçon vient l'encourager de temps en temps.",
'D0A62FF':"Mail va beaucoup mieux.",
'D0A6313':"J'ai vu <F8:0C02> tout à l'heure. Elle se dirigeait vers Rouen.",
'D0A633C':"Mail va mieux. Ça fait plaisir de voir autant de vie ici !",
'D0A6396':"Mais où étais-tu passé ? Ça faisait si longtemps !",
'D0A63DE':"Ces rats sont anormaux !",
'D0A63FD':"Revenez avec des armes et des armures. Ces rats monstrueux nous causent bien du souci !",
'D0A649C':"On peut descendre par la pièce voisine. Je compte sur vous !",
'D0A64C3':"Oh, c'est pas gentil...",
'D0A64D4':"Vous les avez chassés ? Merci infiniment !",
'D0A64F0':"Vous voulez acheter quelque chose ? Je vous ferai un prix.",
'D0A6519':"Descendez l'escalier à côté. Prenez ce qui vous plaît.",
'D0A653F':"Allons, achetez quelque chose. Je vous ferai un prix !",
'D0A656A':"Ah bon ? Repassez donc !",
'D0A6581':"Beau temps et bonne brise !",
'D0A65BC':"Elle n'a toujours pas le moral. Elle a dû avoir une peur terrible...",
'D0A65FD':"Merci, monsieur le singe...",
'D0A661A':"Elle reprend un peu courage. Un garçon vient l'encourager de temps en temps.",
'D0A6656':"Reviens jouer avec moi, monsieur le singe !",
'D0A666E':"Merci de m'avoir sauvée ! J'ai un ami qui vient jouer chaque jour. Je ne suis plus seule !",
'D0A66CE':'Habalt !',
'D0A66D5':"Vous êtes sains et saufs ! Quel soulagement ! Je me faisais du souci pour vous.",
'D0A66FA':"Que faire, maintenant ? On ne peut pas rester indéfiniment à la charge de ces braves gens...",
'D0A6762':'Mora !',
'D0A676C':"Merci, <F8:0C00> et <F8:0C01>. Mes blessures guériront. Et Habalt est si gentil avec moi !",
'D0A679D':"Le violon ? Gardez-le. Mon mari serait plus heureux de savoir que vous en jouez.",
'D0A67D1':"J'ai perdu ma maison et mon jardin, mais j'ai l'impression d'avoir gagné bien plus précieux...",
'D0A6803':"Vous allez dans la forêt des Chats ? Je vais vous enduire de cette huile.",
'D0A682A':"Vous serez si glissants que, même avalés par une plante carnivore, vous passerez à travers ses tiges et ses racines !",
'D0A6860':"Et frotte, et glisse... Et frotte, et glisse...",
'D0A6878':"Voilà qui est fait !",
'D0A6889':"Mais ne vous croyez pas à l'abri parce que vous êtes huilés ! Tout peut arriver dans la forêt des Chats.",
'D0A68C1':"Quelle grenouille prodige ! Galbani serait ravi de la voir.",
'D0A68E7':"Frappez avant d'entrer chez les gens ! C'est compris ?",
'D0A69B4':'Ouki oukikii.',
'D0A69C0':"Il demande à emprunter le violon.",
'D0A69DF':'Oukikii !',
'D0A69EE':"Il veut te remonter le moral.",
'D0A6AFC':"Merci d'avoir sauvé Mail !",
'D0A6B25':"Je n'ai pas pu la sauver... J'avais le derrière en feu ! C'était si chaud que j'ai fui...",
'D0A6B6B':"Je m'en veux ! Un jour, je deviendrai un homme capable de protéger Mail !",
'D0A6BBB':"Ne te crispe pas comme ça. Prends bien soin de Mail.",
'D0A6BD3':'Oui !',
'D0A6BDE':"Courage ! Je te confie Mail.",
'D0A6BF6':"Je fais tout pour remonter le moral à Mail !",
'D0A6C22':"Mail et moi, on s'aime à la folie ! Vous êtes jaloux, hein ?",
'D0A6C62':"Avec tous ces monstres, les marchandises n'arrivent plus.",
'D0A6C8E':"Plus personne n'achète d'armes. Il fait beau... Je vais peut-être aller pique-niquer.",
'D0A6CEF':"Hé ! Pas de bêtises !",
'D0A6D2B':"Frérot ! Y a des trucs qui bougent au sous-sol ! J'ai peur ! On n'y va pas, hein ?",
'D0A6D9C':"Désolé, il ne reste plus rien.",
'D0A6DB2':"Je pars acheter des grenouilles au port de Gorgobina. J'ai hâte d'y être !",
'D0A6E22':"5 000 Giv pièce ! Mais, pour vous, ce sera seulement 50 Giv ! Alors, ça vous tente ?",
'D0A6E71':"Merci bien !",
'D0A6EAB':"Encore trop cher ? Bon, 40 Giv ! Pas un Giv de moins ! À ce prix, c'est du vol !",
'D0A6EF2':"Quel client radin !",
'D0A6F05':"Vous n'avez pas un sou ! Quel client radin !",
'D0A6F25':"Vos sacs sont pleins. Faites un peu de place avant.",
'D0A6F43':"Quoi !? Alors, du balai !",
'D0A6FED':"Une affiche : Je pars chercher la grenouille prodige. Je serai absent un moment. Galbani.",
'D0A7034':"Un drôle d'objet brillant est tombé dans la forêt du nord. À mon avis, c'est un crabe géant !",
'D0A7080':"Savez-vous pourquoi Papi a une montre dans le ventre ?",
'D0A70A7':"Pour ne pas perdre ce souvenir de sa femme, il a avalé sa montre ! C'est la force de l'amour !",
'D0A70E1':"La force de l'amour !",
'D0A70EE':"Autrefois, votre grand-père était chasseur de trésors. Puis il a été appelé à la guerre.",
'D0A711F':"Mais il ne voulait pas se séparer de la montre de sa femme...",
'D0A7140':"Sur le champ de bataille, on risquait de la lui voler. Alors, pour la garder...",
'D0A716D':"Il l'a avalée !",
'D0A7174':"Dans son ventre, personne ne peut la voler. Elle ne s'est jamais arrêtée ! La force de l'amour...",
'D0A71B1':"Vous traversez la forêt du nord pour rentrer chez votre père ? Ce ne sera pas facile !",
'D0A71D6':"De l'autre côté du cristal, ça grouille de monstres !",
'D0A71FA':"On dit que le raz-de-marée a été terrible. Le monde est de plus en plus dangereux...",
'D0A721E':"Lalalalère, lalalaaa ! Alléluia, tralalère !",
'D0A7245':"Lalalalère... Je suis si heureux que j'ai envie de chanter !",
'D0A72AE':"C'est affreux ! C'est affreux ! Rouen a été incendiée !",
'D0A7401':"Frérot ! Où tu vas !? Rouen est en train de brûler !",
'D0A747A':"Je n'ai rien à faire boire aux enfants.",
'D0A748F':"Courage, petit !",
'D0A74B6':"Vends-moi une grenouille.",
'D0A74E0':"Rentre chez toi.",
'D0A752E':"Bon. Alors, prends ça.",
'D0A7559':"Tiens, une mini-potion.",
'D0A757D':"Ça faisait longtemps.",
'D0A75F4':"Faut boire pour supporter ça !",
'D0A760A':"Le patron n'est pas aimable.",
'D0A7626':"Bravo, bravo ! Tiens, prends ça !",
'D0A764B':"Plus de monstres, mais le patron reste aussi peu aimable.",
'D0A7753':"Ne vous souciez pas de l'argent. Vous avez déjà assez souffert comme ça.",
'D0A77C5':"Vous avez tant souffert... Si vous avez besoin de quelque chose, servez-vous.",
'D0A77FF':"Allez, les garçons ! Jouez dehors et déchirez vos vêtements ! On vous en achètera d'autres !",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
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
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch4.json')
for ident,text in rows.items():
 row=byid[ident];assert not row['french'],ident
 row.update(french=wrap(text),status='draft');row['note']+=' Brouillon confronté au japonais ; mise en lignes adaptée au cadre anglais existant. Contexte visuel à relire.'
notes={
'D0A523D':'JP : le singe demande de le suivre ; la plaisanterie sur Miller et le moulin a été ajoutée en anglais.',
'D0A6295':'JP : félicite le singe d’avoir sauvé Mail, sans allusion à la danse.',
'D0A6396':'JP : retrouvailles après une longue absence ; pas une remarque sur la beauté.',
'D0A661A':'JP : elle reprend courage, troisième personne ; pas je comme en anglais.',
'D0A666E':'JP : un ami vient jouer chaque jour et elle n’est plus seule, pas une simple invitation à venir.',
'D0A6803':'猫森 : forêt des Chats. Huile glissante (ぬるぬる油), et non médicament à boire.',
'D0A69C0':'Le nom de l’objet est figé en anglais ; la commande JP F8:1681 n’est pas restaurée ici.',
'D0A6DB2':'JP : port de ゴルゴビナ, Gorgobina ; Oceania est un choix de la version anglaise.',
'D0A7080':'JP : montre dans le ventre (腹), conformément au récit du grand-père.',
'D0A7140':'JP : le grand-père a avalé la montre pour ne pas la perdre à la guerre ; aucun épisode au pub ou ivresse.',
'D0A72AE':'JP : c’est la ville de Rouen qui a brûlé ; la forêt verte de la version anglaise est un contresens.',
'D0A7559':'JP : F8:1652, mini-potion (I081) ; l’anglais a supprimé l’objet précis.',
'D0A764B':'JP : même sans les monstres, le patron reste peu aimable ; pas une magie appartenant au patron.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_sebia.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(len(rows),'répliques ajoutées')
