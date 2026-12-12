from pathlib import Path
p=Path('work/translate_dialogues57.py');s=p.read_text(encoding='utf-8-sig')
fix={'Le Seigneur des ténèbres me donnera sa force ! Je laverai cet affront !':'La force du Seigneur m’aidera à laver cet affront !','La prochaine fois, je vous vaincrai et vous livrerai au Seigneur !':'Je vous vaincrai et vous livrerai au Seigneur, la prochaine fois !','Vous ne maîtrisez même pas le pouvoir des pyramides comme les Anciens. Que pouvez-vous faire ? Abandonnez...':'Sans maîtriser les pyramides comme les Anciens, que pouvez-vous faire ? Abandonnez...'}
for a,b in fix.items():assert a in s;s=s.replace(a,b.replace('’',"'"))
p.write_text(s,encoding='utf-8')
