from pathlib import Path
base=Path('work/translate_dialogues59.py').read_text(encoding='utf-8-sig');a=base.index('rows=');b=base.index("f=r/'projet_fr.json'",a)
rows={
'D09D57C':"Les monstres causent une pénurie. Les prix ont doublé. Désolé !",
'D09D5E9':"Merci ! Voici 500 Giv d'avance.",
'D09D60A':"Ramenez-le-moi, et vous aurez 1000 Giv de récompense.",
'D09D628':"Je compte sur vous !",
'D09D645':"Si vous voyez quelqu'un qui lui ressemble, prévenez-moi.",
'D09D665':"Je veux bien vous vendre quelque chose. Allez donc voir les articles au fond !",
'D09D6C5':"Plus rien en stock ! Avec les monstres dans la forêt, difficile de se réapprovisionner.",
'D09D6F2':"Vous allez bien ? Courage !",
'D09D73A':"Alors, va chercher une grenouille en bas.",
'D09D75A':"J'ai des articles, mais vu la situation, les prix ont doublé. Ne m'en voulez pas !",
'D09D892':"Tiens, prends aussi <F8:1661>. Salue Papy pour moi.",
'D09D8C4':"Repassez me voir !",
'D09D8D3':"Bon courage !",
'D09D8F0':"Au travail ! Faites fortune !",
'D09D910':"Vos poches sont déjà pleines.",
}
notes={
'D09D5E9':'Montant500Giv avance conservé.',
'D09D60A':'JP attraper et ramener contre1000Giv, somme conservée.',
'D09D73A':'JP nom grenouille dynamique absent du flux anglais ; nom commun conservé sans commande ajoutée.',
'D09D892':'JP offre aussi objet, et saluer Papy ; commande article conservée.'}
base=base[:a]+'rows='+repr(rows)+'\n'+base[b:];a=base.index('notes=');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'notes='+repr(notes)+'\n'+base[b:]
base=base.replace('batch59','batch60').replace('dialogue_batch_commercants','dialogue_batch_commerce_recompenses')
Path('work/translate_dialogues60.py').write_text(base,encoding='utf-8')
