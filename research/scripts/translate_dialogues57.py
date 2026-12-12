import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={'D095C1A': "Quelle puissance ! M'infliger autant de dégâts !", 'D095C3E': "Mais je n'en resterai pas là !", 'D095C55': 'Le Seigneur me donnera la force de laver cet affront !', 'D095C85': 'Comment osez-vous ! Quelle humiliation !', 'D095CA6': "C'est quoi, une humiliation ?", 'D095CC0': 'Grr ! Battu par des idiots pareils !', 'D095CE5': "<F8:0C03>, c'est quoi, un idiot ? Ça se mange ?", 'D095D05': 'Je vous vaincrai et vous livrerai au Seigneur, la prochaine fois !', 'D0960A2': 'Sans maîtriser les pyramides comme les Anciens, que pouvez-vous faire ? Abandonnez...', 'D0969A8': 'Aïe... Vous êtes forts. Pardonnez-moi !', 'D09BE08': 'Eh bien, les enfants ? Une dispute avec Papy ?', 'D09BE2E': 'Allez, reposez-vous. De toute façon, les clients ne se bousculent pas.', 'D09BE93': "Ah, c'est vous ! Reposez-vous tant que vous voulez.", 'D09BEEE': "Vous avez chassé les rats d'ici ? Merci beaucoup !", 'D09BF13': 'La chambre du premier étage est à vous. Mais gardez bien le secret sur les rats, hein !'}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch57.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={'D095C1A': 'JP dégâts infligés au locuteur, aucun don divin.', 'D095C55': 'JP menace recevoir force du maître et laver humiliation, pas maître va écraser héros.', 'D095CE5': 'JP demande sens de toboketa puis si comestible ; nom Ponga EN conservé comme adresse, absent JP. Sens drôle rétabli mais adresse à vérifier en scène.', 'D0960A2': 'JP héros incapables de contrôler pyramides comme Anciens, pas héros ont déjà vaincu puissance.', 'D09BF13': 'JP étage2 = premier étage français au-dessus rez-de-chaussée.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_affront_auberge.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')










