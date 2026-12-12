from pathlib import Path
base=Path('work/translate_dialogues46.py').read_text(encoding='utf-8-sig');a=base.index('rows=');b=base.index("f=r/'projet_fr.json'",a)
rows={
'D1A7597':"Il réclame un plus beau gilet. Quel capricieux !",
'D1A75B9':"Je peux lui en faire un ! Tu veux ?",
'D1A75D4':"Oukikiii !!",
'D1A75DF':"Il dit : « Non merci. »",
'D1A75FA':"Frérot, frérot, frérot !",
'D1A7608':"Quoi ? Tu as l'air content.",
'D1A7619':"Héhé ! Juste pour t'appeler !",
'D1A762A':"Idiot. Dors, maintenant.",
'D1A763D':"Bonnyanuit !",
'D1A764B':"Hein ? C'est quoi, ça ?",
'D1A7658':"Une nouvelle façon de dire bonne nuit ! C'est moi qui l'ai inventée !",
'D1A7679':"Je n'y comprends rien.",
'D1A7687':"<F8:0C02>, <F8:0C02> ! Bonnyanuit !",
'D1A769D':"Bonnyanuit, <F8:0C01> !",
'D1A76AB':"Oukikikiii, oukiki !",
'D1A76B9':"<F8:0C03> dit aussi : « Bonnyanuit ! »",
'D1A76D4':"V-vraiment... ?",
'D1A76E4':"Bonnyanuit.",
'D1A76F2':"Bonnyanuit.",
'D1A7700':"Oukikikiii, oukiki !",
}
notes={
'D1A75DF':'JP refus poli えんりょしておきます, pas simple hésitation anglaise.',
'D1A7619':'JP よんでみただけ : appeler son frère pour rien, pas lui montrer quelque chose.',
'D1A763D':'おにゃにゅみにゅー : salutation de bonne nuit inventée par Blue, pas ronflement. Adaptation Bonnyanuit reprise dans toute la conversation.',
'D1A7658':'La réplique explique le mot inventé ; même adaptation Bonnyanuit dans les réponses.',
'D1A7679':'JP incompréhension explicite, pas assentiment.',
'D1A769D':'Nom de Blue présent dans le cadre anglais conservé ; le japonais dit seulement la salutation.'}
base=base[:a]+'rows='+repr(rows)+'\n'+base[b:];a=base.index('notes=');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'notes='+repr(notes)+'\n'+base[b:]
base=base.replace('batch46','batch47').replace('dialogue_batch_reves_grenouilles','dialogue_batch_bonnyanuit')
Path('work/translate_dialogues47.py').write_text(base,encoding='utf-8')
