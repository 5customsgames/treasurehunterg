from pathlib import Path
f=Path('work/translate_dialogues15.py');s=f.read_text(encoding='utf-8');pairs={'Je vous attendais avec impatience.':'Je brûlais de vous voir !','Le pouvoir de la pyramide a disparu ! Rarakyû a détruit le cercueil !':'Plus de pouvoir ! Rarakyû a détruit le cercueil !',"Allons, Shirururin ! Ce n'est pas le prince. C'est un garçon nommé <F8:0C01>, le frère de <F8:0C00>. Shirururin !":"Shirururin ! Ce n'est pas le prince, mais le frère de <F8:0C00>, nommé <F8:0C01>. Shirururin !",'Je vous en prie. Pourriez-vous nous laisser <F8:0C01> pendant trois jours ?':'Laissez-nous <F8:0C01> trois jours, je vous en prie.'}
for a,b in pairs.items():s=s.replace(a,b)
f.write_text(s,encoding='utf-8')
