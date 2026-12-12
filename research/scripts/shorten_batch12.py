from pathlib import Path
f=Path('work/translate_dialogues12.py');s=f.read_text(encoding='utf-8');pairs={"J'aime bien chanter. Mais moi... Mais...":"Chanter, c'est bien. Mais...","La belle voix de Rion scelle les mauvais esprits. Voilà ce qui est écrit.":"On lit : La belle voix de Rion scelle les mauvais esprits.","Les obstinés, personne ne les aime ! Laisse tomber !":"T'es trop collant ! Renonce !","La prochaine fois, on chantera ensemble !":"On chantera ensemble, promis !","Les garçons, la demoiselle, le petit singe : merci beaucoup !":"Les amis, petit singe : merci !","je fais tout sauter avec cette bombe":"je me fais sauter avec cette bombe"}
for a,b in pairs.items():s=s.replace(a,b)
s=s.replace('JP remercie garçons, jeune fille et singe ; détail préservé.','JP remercie garçons, jeune fille et singe ; formule condensée au cadre d’une ligne, singe conservé.')
f.write_text(s,encoding='utf-8')
