import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D0E87FB':"Ça ne s'ouvre pas. Quelque chose est écrit sur la porte... Mais je n'arrive pas",
'D0E881E':"à le lire non plus.",
'D0E888A':"Je suis Goganba. Chatouille mes pieds et saute dans mes yeux. Une fois mes mains saisies,",
'D0E88B1':"masse mes épaules.",
'D0EBF3D':"Enfin vous voilà !",
'D0EBF4B':"Je brûlais de vous voir !",
'D0EC037':"J'ignore par quel art secret, mais un pouvoir immense attire les monstres ici",
'D0EC065':"et les empêche d'en sortir.",
'D0E9F12':"Ces rochers et ce cercle produisent peut-être une force mystérieuse...",
'D0ECB3C':"Plus de pouvoir ! Rarakyû a détruit le cercueil !",
'D0ECB64':"Ou-ouaaah ! Qu'est-ce qu'on fait !?",
'D0ECB78':"Fuyons !",
'D0ECBEE':"Non ! C'est bloqué !",
'D0ECC01':"O-on fait quoi, frérot !?",
'D0ECC2C':"M-mais oui ! C'est ça !!!",
'D0ECC56':"La statue à spirale d'or !",
'D0ECC7F':"Frérot ! Vite ! Utilisons la statue à spirale pour nous enfuir !",
'D0ECE41':"Mais non ! Explorons encore un peu la pyramide !",
'D0EDAED':"Attendez-moi à la salle des banquets, au deuxième étage. Je vous rejoins.",
'D0EDD12':"Allez, mangez donc.",
'D0EDD26':"Youpiii !",
'D0EDD37':"Shirururin ! Ce n'est pas le prince, mais le frère de <F8:0C00>, nommé <F8:0C01>. Shirururin !",
'D0EDD83':"Que se passe-t-il ?",
'D0EDD8F':"Shirururin ne peut toujours pas croire à la mort de son fils.",
'D0EDDBF':"Oui. Un monstre l'a dévoré...",
'D0EDDE1':"Laissez-nous <F8:0C01> trois jours, je vous en prie.",
'D0EDE03':"Shirururin est accablée de chagrin. Laissez-lui faire ce beau rêve, juste trois jours.",
'D0EDE5D':"Q-que se passe-t-il !?",
'D0EDE78':"Quelque chose est tombé sur la colline, derrière !",
'D0EDE98':"Quelque chose brille à Stonehenge, sur la colline derrière le château !",
'D0EDEB5':"Qu'est-ce donc ? Qu'est-ce qui est tombé ?",
'D0EDECB':"Allez vite voir ce que c'est !",
'D0EDEDF':"M-mais ces derniers temps, les monstres rôdent dans les environs...",
'D0EDEFC':"C'est peut-être un espion de Tohto ! C'est un ordre ! Allez voir !",
'D0EDF26':"À vos ordres !",
'D0EDF45':"Je vous le rendrai dans trois jours. D'ici là, elle comprendra peut-être qu'il n'est pas le prince.",
'D0EE20E':"Mon adorable petit bébé !",
'D0EE22C':"Dis, viens jouer avec moi dans la chambre !",
'D0EE25D':"Allons, qu'est-ce que tu racontes, mon prince ? Viens jouer avec moi dans la chambre.",
'D0EE46B':"Mon prince, voyons ! Ne te lie pas à de tels individus ! Trouve-toi de meilleurs amis.",
'D0EE4AB':"Bien sûr ! Le prince n'aurait jamais des amis aussi ennuyeux.",
'D0EE4D7':"Frérot, qu'est-ce qui se passe ? Au secours !",
'D0EE536':"Doucement...",
'D0EE541':"Allez, viens. On sort d'ici.",
'D0EE580':"Mon prince, où vas-tu !? Non, ne t'éloigne pas de moi !",
'D0EE5A7':"Madame, vous vous trompez ! Je ne suis pas le prince ! Hé ! Moi, c'est <F8:0C01> !",
'D0EE5D9':"Viens, mon prince, mon enfant chéri. Viens avec ta maman.",
'D0EE60B':"Ou-ouaaah ! Mais non, vous vous trompez !",
'D0EE675':"Hatchoutchou-hatchou.",
'D0EE683':"Elle dit : Je suis une gentille abeille. Dehors, les abeilles monstrueuses me maltraitent, alors je me suis réfugiée ici.",
'D0EE6DA':"Quoi !? <F8:0C02>, tu parles aussi aux abeilles !?",
'D0EE6FC':"C'est incroyable !",
'D0EE75F':"Au combat, utilisez vos talents. Marchez sur votre piège éjecteur pour vous déplacer. Les haches et les épées tournantes",
'D0EE79A':"repoussent les ennemis autour de vous.",
'D0EE7A8':"Nous sommes au deuxième étage. La salle des banquets est à l'est.",
'D0EE815':"Hein !? Non, non ! Je ne tire pas au flanc !",
'D0EE886':"Euh, non, enfin... Je me reposais juste un peu !",
'D0EE8B6':"La salle des banquets est à cet étage.",
'D0EE8CC':"La reine loge au premier étage. Pour y aller, prenez l'escalier à l'est de la salle du trône, au rez-de-chaussée.",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch15.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D0E87FB':'Phrase répartie avec E881E ; source JP commune au premier segment.',
'D0E881E':'Suite française de E87FB, pas de source JP indépendante.',
'D0E888A':'JP pieds, yeux, mains, épaules ; consignes distinctes de la paraphrase anglaise. Suite E88B1.',
'D0E88B1':'Suite de E888A ; 肩 confirmé par lecture du glyphe346.',
'D0EBF4B':'Suite de EBF3D ; source JP commune au premier segment.',
'D0EC037':'JP la pyramide attire et emprisonne les monstres, pas hypothèse de recherche. Suite EC065.',
'D0EC065':'Suite de EC037 ; pas de source JP indépendante.',
'D0E9F12':'岩 rocher, 陣 cercle/formation ; les prétendus camps anglais ne sont pas un campement. Aspect visuel à confronter.',
'D0ECB3C':'JP cercueil détruit, cause de la perte de pouvoir, pas faute vague.',
'D0EDD37':'シルルリン : Shirururin, pas Charlene. Nom propre à harmoniser dans les autres scènes.',
'D0EDAED':'Numérotation française : 3階 = deuxième étage, 1階 = rez-de-chaussée.',
'D0EE75F':'Conseil réparti avec EE79A. Piège éjecteur pour se déplacer, armes pour repousser les ennemis.',
'D0EE79A':'Suite de EE75F ; même source japonaise, pas de source indépendante.',
'D0EE8B6':'JP salle à cet étage ; aucune consigne de prendre cet escalier.',
'D0EE8CC':'Numérotation française des étages ; escalier est accessible depuis salle du trône au rez-de-chaussée.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_chateau.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
