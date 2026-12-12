from pathlib import Path
f=Path('work/translate_dialogues33.py');s=f.read_text(encoding='utf-8');pairs={'Que de jeunes malpolis, de nos jours !':'Ces jeunes ! Tous malpolis !',"Ce vieux monde va s'effondrer. Bientôt, le Serpent-Monde Jormungand sortira de son profond sommeil !":'Ce vieux monde périra. Le Serpent-Monde Jormungand va sortir de son sommeil !','Oh, vos sacs sont pleins ! Je vous donne seulement la tablette de pierre.':'Sacs pleins ! Juste la tablette de pierre, alors.','Il ne faut pas ressusciter Jormungand... Il détruirait le monde... Argh...':'Jormungand ne doit pas revenir ! Le monde périrait... Argh...'}
for a,b in pairs.items():s=s.replace(a,b)
f.write_text(s,encoding='utf-8')
