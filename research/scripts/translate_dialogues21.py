import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D0F4C41':"Des insensés ont ressuscité le roi démon !",
'D0F4C63':"Et maintenant, il veut briser le sceau de Jormungand !",
'D0F4C99':"Quoi ? Qu'est-ce que c'était ?",
'D0F4CA8':"Oukikiii !",
'D0F4CB3':"Il dit que c'est un message des fées emprisonnées.",
'D0F4D9B':"Q-qui êtes-vous ? Que m'est-il arrivé ?",
'D0F4DB9':"C'est vous qui m'avez fait quelque chose, tout à l'heure ? Qu'avez-vous fait !?",
'D0F4E0D':"R-reculez ! Ne m'approchez pas !",
'D0F4F57':"Un tel objet tombé du ciel... Quelle époque dangereuse !",
'D0F4F7D':"Une fille est partie en courant, tout en pleurs. La forêt est pourtant si dangereuse avec ses monstres...",
'D0F4FC5':"Rouen a brûlé... Qu'est-ce que je vais faire, maintenant ?",
'D0F4FEB':"<F8:0C02> est partie vers Rouen. Vous vous êtes disputés ?",
'D0F5018':"Je pense retourner voir les ruines de Rouen, pour commencer.",
'D0F59E3':"Et madame Mora !?",
'D0F5AF8':"Habalt !",
'D0F5B05':"Ma précieuse maison ! Elle va brûler !",
'D0F5B20':"Tu vas brûler aussi si tu restes ! Fuyons !",
'D0F5B42':"Ah... D'accord !",
'D0F5BF2':"Ne vous inquiétez pas pour moi. Emportez ceci et fuyez... Le dernier violon fabriqué par mon mari...",
'D0F5D81':"Je m'occupe de Mora. Vous, trouvez Papi !",
'D0F635B':"J'ai tapé sur les flammes pour les éteindre, mais",
'D0F637E':"c'est incontrôlable ! Vous feriez mieux de fuir !",
'D0F6459':"Oh ! Mon corps s'est embrasé dans l'incendie ! Aïe, ça brûle !",
'D0F65A2':"Au secours ! Au secours !",
'D0F65B6':"C'est la voix de Mail !",
'D0F6686':"Grand frère, au secours !",
'D0F670E':"Je vais essayer par derrière !",
'D0F6FCE':"<F8:0C03>, mets Mail en sécurité !",
'D0F6FFE':"Ou... Ou... Bouhouhou !",
'D0F7053':"Bravo, <F8:0C03> !",
'D0F7114':"Oukikiii !",
'D0F7322':"Ne venez pas ! N'approchez pas ! Fuyez !",
'D0F7379':"Attendez, restez ici. Pour moi, c'est trop tard...",
'D0F7399':"<F8:0C00>, <F8:0C01>... Protégez ces deux-là. Les ténèbres les pourchassent...",
'D0F73D6':"Elle s'est arrêtée...",
'D0F73E5':"L'horloge... Elle s'est arrêtée...",
'D0F740C':"Après tant et tant de temps...",
'D0F7A24':"Papi !",
'D0F7A3B':"Qu'est-ce que tu dis ? Elle marche ! J'entends son tic-tac !",
'D0F7A5D':"Ça va aller, Papi !",
'D0F7A70':"...<F8:1A14>...<F8:1A14>L'horloge...<F8:1A14>s'est...<F8:1A14>arrêtée.",
'D0F7AD8':"J'enterre aussi ce fruit d'épée que Papi aimait tant.",
'D0F7B84':"Papi ! Je cherche un médecin !",
'D0F7BBE':"Papi... Papi...",
'D0F7BE3':"Viens. Je te protégerai.",
'D0F7C4C':"Papi.",
'D0F7CB8':"C'est parce que les monstres nous recherchent que tout ça est arrivé...",
'D0F7D04':"Je vais aussi enterrer ce fruit d'épée... Celui que votre grand-père disait aimer...",
'D0F7D6C':"... Je n'avais pas assez de force... Alors... Tout ça...",
'D0F7DBE':"L'horloge de Papi vivra toujours... Dans nos coeurs...",
'D0F81A2':"Ou-ouaaah !",
'D0F81AF':"Dou-ouaaah !",
'D0F81BC':"Kyaaa !",
'D0F81C7':"Oukikiii !",
'D0F824C':"Aïe !",
'D0F8613':"Bienvenue, <F8:0C00>, <F8:0C01>, <F8:0C02> et <F8:0C03>.",
'D0F8633':"<F8:0C01>, cela faisait longtemps. Enfin, nous nous retrouvons.",
'D0F8653':"Frérot ! Cette dame est déjà apparue dans mes rêves !",
'D0F8673':"Où sommes-nous ?",
'D0F8683':"Voici Atlantis, le continent englouti",
'D0F8697':"dans les distorsions du monde.",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch21.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D0F4C63':'ヨルムガント harmonisé avec B100 Jormungand, pas Bone Dino.',
'D0F4F7D':'JP départ en courant et en pleurs ; direction de la forêt pas explicitement affirmée.',
'D0F5AF8':'Habalt, cohérent avec les dialogues initiaux ; anglais Harbatle.',
'D0F635B':'JP raconte des tentatives d’extinction, pas tutoriel direct au bouton. Suite F637E.',
'D0F637E':'Suite de F635B ; source JP commune.',
'D0F670E':'JP le locuteur essaie de passer derrière, pas impératif adressé au groupe.',
'D0F7A3B':'JP nie l’arrêt de l’horloge et en entend le tic-tac ; anglais parle à tort de la voix du grand-père.',
'D0F7AD8':'JP enterre le fruit d’épée aimé par Papi, pas déclaration sur l’amour parental. I096 harmonisé ; variable JP absente EN, nom écrit en toutes lettres.',
'D0F7BE3':'JP promet de protéger son interlocutrice ; phrase absente de l’anglais.',
'D0F7D04':'JP enterrement du fruit aimé du grand-père, pas plantation ensemble d’une pousse d’épée.',
'D0F7D6C':'JP manque de pouvoir personnel de la locutrice, pas insuffisance collective.',
'D0F8633':'JP retrouvailles après une longue absence, pas première rencontre.',
'D0F8683':'Nom Atlantis conservé avec les brouillons précédents, harmonisation éditoriale française éventuelle. Suite F8697.',
'D0F8697':'Suite de F8683 ; source JP commune.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_incendie.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
