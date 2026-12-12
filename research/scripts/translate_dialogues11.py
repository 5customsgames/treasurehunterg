import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D0BA8BB':"Visiteurs : autre entrée.",
'D0BA8DB':"Hein ? Un projet d'étude de la pyramide ? Et les plans de la machine-taupe ? C'est quoi, ça ?",
'D0BA9A4':"Ouah ! C'est quoi, ça !?",
'D0BA9FF':"Frérot ! Entrons, entrons !",
'D0BAF8B':"Nous voilà arrivés !",
'D0BAF9A':"Tout va bien. Je devrais même vous remercier. Cela faisait si longtemps ! Nager en toute liberté... Quel bonheur !",
'D0BAFE1':"Ah, je me repose tranquillement. Mais j'ai retrouvé le plaisir de nager. Je ne tiendrai peut-être pas en place !",
'D0BB019':"Oui, à une prochaine fois !",
'D0BB02A':"D'accord !",
'D0BB073':"Attends ici. Je vais vite te chercher une Potion extrême.",
'D0BB08F':"D'accord !",
'D0BB0D8':"J'ai apporté la Potion extrême !",
'D0BB0EA':"Hé... C'est la Potion extrême ! Hé !",
'D0BB105':"Hé, Baleine ! Hé ! Réponds-nous !",
'D0BB126':"Hé ! Réponds, je t'en prie !",
'D0BB150':"Tu nous as attendus !",
'D0BB164':"Il ne répond pas...",
'D0BB183':"Je n'entends rien... Je n'entends plus le son de la vie.",
'D0BB1AA':"Même avec tout ce sommeil, tu aurais dû tenir encore un peu...",
'D0BB1C6':"Bouhouhou... Snif... Snif...",
'D0BB1DD':"Monsieur Baleine !",
'D0BB1ED':"On aurait dû venir plus tôt...",
'D0BB213':"Oukikiii !",
'D0BB22A':"Je me sens bizarre...",
'D0BB239':"Monsieur Baleine est à bout...",
'D0BB24D':"C'est parce qu'on traîne ! Il faut vite trouver une Potion extrême !",
'D0BB296':"Merci.",
'D0BB2A4':"Il saigne encore... On va vite chercher une Potion extrême. Attends-nous.",
'D0BB2D3':"Reste ici. On te l'apporte tout de suite.",
'D0BB30E':"Merci !",
'D0BB31C':"Attends-nous !",
'D0BB344':"Merci.",
'D0BB34F':"Comment va votre blessure ?",
'D0BB361':"Ce ne sera pas long. Attendez-nous.",
'D0BB37B':"Une fois guéri avec la Potion extrême, vous nagerez autant que vous voudrez. Pour l'instant, pas d'imprudences !",
'D0BB3CE':"Oukikiii !",
'D0BB40D':"Ne vous fâchez pas ! Je nageais juste un peu dans les environs.",
'D0BB432':"Merci.",
'D0BB43B':"Elle est efficace, cette huile ! Je me sens déjà bien mieux. Merci.",
'D0BB45A':"On se reverra quelque part !",
'D0BB46D':"Un jour, c'est sûr.",
'D0BB47D':"Alors, à bientôt.",
'D0BB4DA':"Il est parti... Avec de telles blessures...",
'D0BB500':"Pourquoi ? Dis-moi pourquoi !",
'D0BB52A':"Baleine !? Il n'est plus là !",
'D0BB577':"J'étais inquiète. Je croyais que vous étiez parti.",
'D0BB59B':"Monsieur Baleine...",
'D0BB5D6':"Oukikiii !",
'D0BB608':"Baleine ! Avec cette blessure !",
'D0BB623':"Tiens, la Potion extrême.",
'D0BB643':"Oui, on se reverra, c'est sûr.",
'D0BB65F':"C'est promis.",
'D0BB695':"Vite, allons chercher une Potion extrême !",
'D0BB6AE':"J'ai un mauvais pressentiment. Et s'il ne nous attendait pas ?",
'D0BB6D0':"Il a dit d'accord.",
'D0BB6E0':"Mais j'ai peur qu'il reparte nager au beau milieu de l'océan, blessé comme il est...",
'D0BB707':"Dépêchons-nous, en tout cas !",
'D0BB730':"Bouhouhou... Snif... Snif...",
'D0BB742':"Ne pleure pas.",
'D0BB74C':"Baleine... Monsieur Baleine...",
'D0BB9D0':"Voici notre graaande invention : la machine-taupe !!!",
'D0BB9FC':"Montez ! On rentre à toute vitesse !",
'D0BBA17':"Je vous écouterai de retour à la tour !",
'D0BBA3D':"Machine-taupe ! En avaaant !",
'D0BBA77':"Ah ! Ah ! Le moteur a brûlé ! Mon invention serait-elle une erreur ?",
'D0BBABE':"Non ! Mon génie ne saurait se tromper ! Alors, pourquoi ? Un échec ?",
'D0BBAF7':"Mais on ne peut rien faire si l'on a peur de l'échec !",
'D0BBB24':"... Bon, réparons.",
'D0BBB3D':"On ne peut rien faire si l'on a peur de l'échec !!",
'D0BBBA9':"La machine-taupe ?",
'D0BBCB1':"La machine-taupe !!",
'D0BBD13':"On n'y peut rien !",
'D0BBD26':"Ça va prendre du temps. Si vous attendez, la nuit va tomber.",
'D0BBD52':"Ça n'a pas l'air facile à réparer.",
'D0BBD6D':"Reposez-vous dans la ville voisine.",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch11.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D0BB1C6':'JP うぇぇぇん ぐすん : pleurs et reniflements, pas ronflements anglais.',
'D0BB1ED':'JP regret de ne pas être arrivés plus tôt, pas reproche au destinataire.',
'D0BB6E0':'JP crainte de le voir repartir malgré sa blessure ; anglais nie au contraire cette possibilité.',
'D0BB40D':'JP demande de ne pas se fâcher et reconnaît une sortie à la nage, pas simple question.',
'D0BB43B':'JP huile explicitement nommée ; Potion extrême suit la terminologie I125.',
'D0BBAF7':'JP réflexion sur la peur de l’échec ; aucune panne supplémentaire de transmission.',
'D0BBB3D':'JP répétition comique de la peur de l’échec, pas nouvelle panne.',
'D0BBD26':'日が暮れる : la nuit tombera, pas risque de brûler en attendant.',
'D0BBD52':'JP réparation difficile, pas diagnostic de rotateur ajouté en anglais.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_baleine_machine.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
