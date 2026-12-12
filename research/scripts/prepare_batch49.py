from pathlib import Path
base=Path('work/translate_dialogues48.py').read_text(encoding='utf-8-sig');a=base.index('rows=');b=base.index("f=r/'projet_fr.json'",a)
rows={
'D1A7922':"Tu connais la statue de Moskavemnenko ?",
'D1A793C':"Moska... quoi ? Qu'est-ce que c'est ?",
'D1A794F':"Un Oopart que j'ai inventé ! C'est super bon !",
'D1A796F':"Tu viens de dire que c'était une statue de pierre.",
'D1A7984':"Oui, mais cette pierre est bonne ! Elle croque sous la dent, et quel goût !",
'D1A79AC':"Au bord du lit, c'est tout frais. C'est agréable, hein ?",
'D1A79CA':"Ne tombe pas.",
'D1AF4E4':"Oui, je vais bien.",
'D1AF4F3':"<F8:0C03> s'est tordu la patte.",
'D1AF509':"<F8:0C03>, tu vas bien ?",
'D1AF51B':"Il dit que ça va vite guérir.",
'D1AF54C':"Oukikiii !",
'D1AF55B':"Oukikikii.",
'D1AF571':"<F8:0C02> ! <F8:0C03> ! Vous allez bien ?",
'D1AF607':"Frérot, c'est quoi, la Statuette d'or ? Je peux l'essayer ?",
'D1AF640':"Au nord, la forêt d'Herman est pleine de monstres de feu. Le mieux, c'est une arme de glace et une armure qui protège du feu.",
'D1AF6AC':"On vante la vue sur la mer, mais l'auberge n'est qu'un trou dans le mur. Au moins, la nuit n'est pas chère !",
'D1AF6E6':"Vous avez chassé les rats ? Dites-le à l'aubergiste ! Il vous laissera sûrement dormir gratuitement.",
'D1AF714':"Un fabricant de remèdes extraordinaires loge à l'auberge, paraît-il.",
'D1AF736':"Les rats ont disparu, mais les prix n'ont pas augmenté ! C'est une bonne auberge.",
}
notes={
'D1A7922':'モスカベムネンコ : nom inventé rendu Moskavemnenko ; abréviation dans la réponse. Jeu de son japonais スケベ non explicité en français.',
'D1A794F':'JP seulement délicieux, aucune puissance ajoutée contrairement à EN.',
'D1A79AC':'JP fraîcheur au bord du lit, prépare avertissement de chute 1A79CA.',
'D1A79CA':'JP 落ちるなよ avertit de ne pas tomber ; réponse EN étrange écartée.',
'D1AF4F3':'JP entorse/torsion de la patte, pas jambes toutes tordues.',
'D1AF607':'JP demande aussi permission de tester la statuette I132 ; nom français harmonisé.',
'D1AF640':'JP arme de glace 氷, pas eau EN ; armure qui protège du feu et non forcément armure élément feu.',
'D1AF6AC':'JP auberge bon marché malgré vue vantée ; contraste trou dans le mur conservé.',
'D1AF6E6':'JP conseille de demander à aubergiste, locuteur ne promet pas lui-même la gratuité.',
'D1AF714':'JP fabricant de remèdes qui loge ici ; aucun remède offert automatiquement en dormant.'}
base=base[:a]+'rows='+repr(rows)+'\n'+base[b:];a=base.index('notes=');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'notes='+repr(notes)+'\n'+base[b:]
base=base.replace('batch48','batch49').replace('dialogue_batch_confidences','dialogue_batch_statue_auberge')
Path('work/translate_dialogues49.py').write_text(base,encoding='utf-8')
