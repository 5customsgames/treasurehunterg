from pathlib import Path
import json
r=Path('outputs/treasure_hunter_fr');f=r/'projet_fr.json';p=json.loads(f.read_text(encoding='utf-8'));e=next(e for e in p['entries'] if e['id']=='D05FCF1');assert e['category']=='dialogues';e['category']='tutorials';f.write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=r/'dialog_categories.json';p=json.loads(f.read_text(encoding='utf-8'));p['categories']['D05FCF1']='tutorials';f.write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=Path('work/check_editor.py');s=f.read_text(encoding='utf-8');assert "('tutorials',135)" in s;f.write_text(s.replace("('tutorials',135)","('tutorials',136)"),encoding='utf-8')
base=Path('work/translate_dialogues56.py').read_text(encoding='utf-8-sig');a=base.index('rows=');b=base.index("f=r/'projet_fr.json'",a)
rows={
'D095C1A':"Quelle puissance ! M'infliger autant de dégâts !",
'D095C3E':"Mais je n'en resterai pas là !",
'D095C55':"Le Seigneur des ténèbres me donnera sa force ! Je laverai cet affront !",
'D095C85':"Comment osez-vous ! Quelle humiliation !",
'D095CA6':"C'est quoi, une humiliation ?",
'D095CC0':"Grr ! Battu par des idiots pareils !",
'D095CE5':"<F8:0C03>, c'est quoi, un idiot ? Ça se mange ?",
'D095D05':"La prochaine fois, je vous vaincrai et vous livrerai au Seigneur !",
'D0960A2':"Vous ne maîtrisez même pas le pouvoir des pyramides comme les Anciens. Que pouvez-vous faire ? Abandonnez...",
'D0969A8':"Aïe... Vous êtes forts. Pardonnez-moi !",
'D09BE08':"Eh bien, les enfants ? Une dispute avec Papy ?",
'D09BE2E':"Allez, reposez-vous. De toute façon, les clients ne se bousculent pas.",
'D09BE93':"Ah, c'est vous ! Reposez-vous tant que vous voulez.",
'D09BEEE':"Vous avez chassé les rats d'ici ? Merci beaucoup !",
'D09BF13':"La chambre du premier étage est à vous. Mais gardez bien le secret sur les rats, hein !",
}
notes={
'D095C1A':'JP dégâts infligés au locuteur, aucun don divin.',
'D095C55':'JP menace recevoir force du maître et laver humiliation, pas maître va écraser héros.',
'D095CE5':'JP demande sens de toboketa puis si comestible ; nom Ponga EN conservé comme adresse, absent JP. Sens drôle rétabli mais adresse à vérifier en scène.',
'D0960A2':'JP héros incapables de contrôler pyramides comme Anciens, pas héros ont déjà vaincu puissance.',
'D09BF13':'JP étage2 = premier étage français au-dessus rez-de-chaussée.'}
base=base[:a]+'rows='+repr(rows)+'\n'+base[b:];a=base.index('notes=');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'notes='+repr(notes)+'\n'+base[b:]
base=base.replace('batch56','batch57').replace('dialogue_batch_atlantis','dialogue_batch_affront_auberge')
Path('work/translate_dialogues57.py').write_text(base,encoding='utf-8')
