import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
rows={'D1A7922': 'Tu connais la statue de Moskavemnenko ?', 'D1A793C': "Moska... Quoi donc ?", 'D1A794F': "Un Oopart que j'ai inventé ! C'est super bon !", 'D1A796F': "Une statue en pierre, non ?", 'D1A7984': 'Mais elle est bonne ! Croquante et pleine de goût !', 'D1A79AC': "Au bord du lit, c'est tout frais. C'est agréable, hein ?", 'D1A79CA': 'Ne tombe pas.', 'D1AF4E4': 'Oui, je vais bien.', 'D1AF4F3': "<F8:0C03> s'est tordu la patte.", 'D1AF509': '<F8:0C03>, tu vas bien ?', 'D1AF51B': 'Il dit que ça va vite guérir.', 'D1AF54C': 'Oukikiii !', 'D1AF55B': 'Oukikikii.', 'D1AF571': '<F8:0C02> ! <F8:0C03> ! Ça va ?', 'D1AF607': "Frérot, c'est quoi, la Statuette d'or ? Je peux l'essayer ?", 'D1AF640': "Au nord, la forêt d'Herman est pleine de monstres de feu. Le mieux, c'est une arme de glace et une armure qui protège du feu.", 'D1AF6AC': "Vue sur mer, mais l'auberge est un trou dans le mur ! Au moins, c'est bon marché.", 'D1AF6E6': "Vous avez chassé les rats ? Dites-le à l'aubergiste : il vous logera sûrement gratis !", 'D1AF714': "Un as des remèdes logerait à l'auberge.", 'D1AF736': "Les rats ont disparu, mais les prix n'ont pas augmenté ! C'est une bonne auberge."}
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);byid={x['id']:x for x in project['entries']}
errors=[]
for ident,text in rows.items():
 row=dict(byid[ident]);row['french']=p.wrap_dialogue(text,rom,font);
 try:p.validate_translation(row,rom,font)
 except ValueError as ex:errors.append(str(ex)+' '+repr(row['french']))
 assert not byid[ident]['french'],ident
if errors:print('\n'.join(errors));raise SystemExit(1)
shutil.copyfile(f,'work/projet_fr_before_dialogue_batch49.json')
for ident,text in rows.items():
 row=byid[ident];row.update(french=p.wrap_dialogue(text,rom,font),status='draft');row['note']+=' Brouillon confronté au japonais ; cadre anglais conservé. Scène originale à vérifier.'
notes={'D1A7922': 'モスカベムネンコ : nom inventé rendu Moskavemnenko ; abréviation dans la réponse. Jeu de son japonais スケベ non explicité en français.', 'D1A794F': 'JP seulement délicieux, aucune puissance ajoutée contrairement à EN.', 'D1A79AC': 'JP fraîcheur au bord du lit, prépare avertissement de chute 1A79CA.', 'D1A79CA': 'JP 落ちるなよ avertit de ne pas tomber ; réponse EN étrange écartée.', 'D1AF4F3': 'JP entorse/torsion de la patte, pas jambes toutes tordues.', 'D1AF607': 'JP demande aussi permission de tester la statuette I132 ; nom français harmonisé.', 'D1AF640': 'JP arme de glace 氷, pas eau EN ; armure qui protège du feu et non forcément armure élément feu.', 'D1AF6AC': 'JP auberge bon marché malgré vue vantée ; contraste trou dans le mur conservé.', 'D1AF6E6': 'JP conseille de demander à aubergiste, locuteur ne promet pas lui-même la gratuité.', 'D1AF714': 'JP fabricant de remèdes qui loge ici ; aucun remède offert automatiquement en dormant.'}
for ident,note in notes.items():byid[ident]['note']+=' '+note
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');Path('work/dialogue_batch_statue_auberge.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'répliques ajoutées')



