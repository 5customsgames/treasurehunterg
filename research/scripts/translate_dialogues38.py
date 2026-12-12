import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={
'D1919E6':"Oooh ! Dans ma tête, tout est permis ! Tout !",
'D191A13':"Oooh ! Que faire de ces fantasmes sans fin !?",
'D191A41':"Ouf... Les fantasmes se sont calmés. Mais... Je me sens un peu seul...",
'D191A7E':"Apportez une grenouille, je l'achète 40 Giv.",
'D191AE0':"Je prends donc <F8:04015D0170> grenouilles et vous remets <F8:04035E0170> Giv. Voici.",
'D191B11':"Alors, à bientôt.",
'D191B83':"Bien, alors voici.",
'D191B9F':"Pas assez d'argent ? Rien à faire, alors.",
'D191BB9':"Vos sacs sont pleins. Faites de la place et revenez.",
'D191BDF':"Une poupée si jolie, pourtant...",
'D1928B1':"Nous sommes bien arrivés !",
'D1928D8':"Regardez dans l'urne !",
'D192909':"Une urne ici aussi !?",
'D192921':"Bien sûr ! J'ai inventé l'urne !",
'D19293F':"Quoi ? Alors, celle de chez Mio...",
'D192960':"Hahaha ! Un cadeau offert de tout coeur à ma chère Mio !",
'D1929A3':"Enfin breeef ! Regardez dans l'urne !",
'D1929FC':"Papa ! Encore gravement blessé !",
'D192A18':"Dr Hello ! Où est Papa ? Où s'est-il effondré ?",
'D192A3B':"À l'ouest d'ici, à Rekur, sans doute.",
'D192A52':"Allons à Rekur ! Papa est là-bas !",
'D192A6C':"Dites à votre père que l'Oiseau de fer est réparé, sauf sa source d'énergie.",
'D192AA7':"Quoi ! Vous l'avez déjà trouvé !? Impossible. Vous avez oublié quelque chose ? Rekur est à l'ouest.",
'D192ADA':"Compris ?",
'D192BEE':"Nous voilà donc revenus à la tour de Babel...",
'D192C16':"Dr Hello ! L'Oiseau de fer est réparé, j'espère !",
'D192C3B':"Pas d'ironie ! L'Oiseau de fer ! J'ai <F8:1689> !",
'D192C95':"Tiens, Brown, le petit égaré ! Tes fils t'ont enfin retrouvé ?",
'D192CBD':"Suivez-moi.",
'D192DCF':"Quoi !? C'est l'Oiseau de fer où Papa est monté !",
}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch38.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={
'D1919E6':'JP imagination libre sans limites, pas simple agitation des pensées.',
'D192921':'JP urne d’observation présentée comme son invention ; terme cohérent avec les dialogues antérieurs.',
'D1929FC':'JP le père est ENCORE gravement blessé, répétition conservée.',
'D192A6C':'JP tout sauf partie motrice réparé, objet/but inchangé.',
'D192AA7':'Réplique répartie avec 192ADA.',
'D192ADA':'Suite de 192AA7 ; source JP commune.',
'D192BEE':'Tour de Babel, pas dôme.',
'D192C3B':'皮肉 : ironie, confirmé par lecture des glyphes 387皮265肉 ; commande de plume préservée.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_urne_babel.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')
