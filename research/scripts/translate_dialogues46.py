import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={'D1A7362': 'Ça me frotte dans le dos.', 'D1A7372': 'Ça fait un peu mal.', 'D1A7382': 'Ça frotte, ça frotte ! Hahaha ! Ça frotte encore ! Aïe, aïe ! Hahaha !', 'D1A73C1': 'Dors, maintenant !', 'D1A73D4': "Frérot, l'autre jour, j'ai rêvé que j'étais une grenouille. Tu m'avais attrapé...", 'D1A7404': "Je coassais, mais on me vendait, on m'ouvrait en deux, on me salait, puis on me faisait griller...", 'D1A7439': "Et toi, tu me mangeais en disant que c'était bon ! Je fondais dans ton estomac... Quelle peur !", 'D1A746D': "C'est quoi, ce rêve ? Fais plutôt de beaux rêves !", 'D1A748A': 'Alors, la prochaine fois, on sera tous les deux des grenouilles dans mon rêve !', 'D1A74B9': 'Deux grenouilles ensemble dans le même estomac...', 'D1A74D7': 'Hihihi... Je vais te fendre le crâne à coups de hache...', 'D1A74F5': "<F8:0C01> ! Qu'y a-t-il !?", 'D1A750F': 'Mmm... Hache... Ma hache...', 'D1A7523': "Tss. Il parle en dormant... Qu'est-ce qu'il peut bien rêver ?", 'D1A7542': 'Oukikikiii !', 'D1A754E': "Qu'y a-t-il, <F8:0C03> ?", 'D1A755C': 'Oukikikiii !!', 'D1A7568': 'Mais ça...', 'D1A7576': 'Oukikii, oukikii !', 'D1A7584': 'Hé, de quoi vous parlez ?'}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch46.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={'D1A7362': 'JP ゴリゴリ frottement appuyé, repris dans la réplique suivante ; pas simple chatouillement.', 'D1A7404': 'JP décrit vente, ouverture, salage et cuisson de la grenouille ; détails omis dans la version anglaise rétablis.', 'D1A7439': 'JP dissolution dans l’estomac et peur conservées.', 'D1A74B9': 'JP deux grenouilles dans le même estomac ; image explicite conservée.', 'D1A74D7': 'JP menace de fendre le crâne à la hache, pas seulement couper en deux.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_reves_grenouilles.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')


