from pathlib import Path
base=Path('work/translate_dialogues45.py').read_text(encoding='utf-8-sig'); a=base.index('rows={'); b=base.index("f=r/'projet_fr.json'",a)
rows={
'D1A7362':"Ça me frotte dans le dos.",
'D1A7372':"Ça fait un peu mal.",
'D1A7382':"Ça frotte, ça frotte ! Hahaha ! Ça frotte encore ! Aïe, aïe ! Hahaha !",
'D1A73C1':"Dors, maintenant !",
'D1A73D4':"Frérot, l'autre jour, j'ai rêvé que j'étais une grenouille. Tu m'avais attrapé...",
'D1A7404':"Je coassais, mais on me vendait, on m'ouvrait en deux, on me salait, puis on me faisait griller...",
'D1A7439':"Et toi, tu me mangeais en disant que c'était bon ! Je fondais dans ton estomac... Quelle peur !",
'D1A746D':"C'est quoi, ce rêve ? Fais plutôt de beaux rêves !",
'D1A748A':"Alors, la prochaine fois, on sera tous les deux des grenouilles dans mon rêve !",
'D1A74B9':"Deux grenouilles ensemble dans le même estomac...",
'D1A74D7':"Hihihi... Je vais te fendre le crâne à coups de hache...",
'D1A74F5':"<F8:0C01> ? Hé ! Qu'est-ce qui te prend !?",
'D1A750F':"Mmm... Hache... Ma hache...",
'D1A7523':"Tss. Il parle en dormant... Qu'est-ce qu'il peut bien rêver ?",
'D1A7542':"Oukikikiii !",
'D1A754E':"Qu'y a-t-il, <F8:0C03> ?",
'D1A755C':"Oukikikiii !!",
'D1A7568':"Mais ça...",
'D1A7576':"Oukikii, oukikii !",
'D1A7584':"Hé, de quoi vous parlez ?",
}
notes={
'D1A7362':'JP ゴリゴリ frottement appuyé, repris dans la réplique suivante ; pas simple chatouillement.',
'D1A7404':'JP décrit vente, ouverture, salage et cuisson de la grenouille ; détails omis dans la version anglaise rétablis.',
'D1A7439':'JP dissolution dans l’estomac et peur conservées.',
'D1A74B9':'JP deux grenouilles dans le même estomac ; image explicite conservée.',
'D1A74D7':'JP menace de fendre le crâne à la hache, pas seulement couper en deux.'}
base=base[:a]+'rows='+repr(rows)+'\n'+base[b:]
na=base.index('notes={');nb=base.index('for ident,note in notes.items()',na)
base=base[:na]+'notes='+repr(notes)+'\n'+base[nb:]
base=base.replace('batch45','batch46').replace('dialogue_batch_nuit_souvenirs','dialogue_batch_reves_grenouilles')
Path('work/translate_dialogues46.py').write_text(base,encoding='utf-8')
