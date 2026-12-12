from pathlib import Path
base=Path('work/translate_dialogues51.py').read_text(encoding='utf-8-sig');a=base.index('rows=');b=base.index("f=r/'projet_fr.json'",a)
rows={
'D017929':"Ne poussez pas comme ça !",
'D017980':"Merci beaucoup !",
'D02939F':"Ça marche ! Je me sens plutôt bien !",
'D0293C8':"  Vous allez bien ?",
'D0293DE':"Oui, ça va. Ce remède est incroyable ! Je n'ai plus mal du tout !",
'D02940F':"Je vais souffler...",
'D029440':"Je vais souffler. Attention !",
'D0294A4':"L'air est froid. Mon souffle sort sous forme de vapeur !",
'D0294D2':"Nager dans cette belle et vaste mer... Quel bonheur !",
'D0294FD':"  Dis, pourquoi tu sais parler comme les humains ?",
'D029524':"C'est très ancien. Mon grand-père le tenait déjà de son grand-père.",
'D029554':"On portait déjà des humains sur le dos. Pour mettre fin à un conflit, ils ont emporté la Statuette d'or sur une île.",
'D029598':"Au retour, la mer s'est soudain fendue en deux ! Engloutis dans la faille...",
'D0295D8':"ils se sont évanouis. À leur réveil, ils comprenaient et parlaient la langue des humains.",
'D029603':"J'ignore pourquoi. Mais je sens que vous pourrez résoudre ce mystère.",
'D029644':"  I-il y a quelque chose !",
'D0296A8':"  Qu'y a-t-il ?",
'D0296C0':"  Ouin... Je me sens mal...",
'D0296DF':"  Le mal de mer ?",
'D0296F4':"  Le mal de baleine ! C'est sur monsieur Baleine qu'on est... Beurk !",
}
notes={
'D017929':'JP おさないで ne poussez pas ; EN jeu sur childish ne correspond pas au contexte.',
'D02939F':'Pause F8:1A3C japonaise absente du cadre anglais ; flux anglais conservé.',
'D0294A4':'JP explique souffle en vapeur à cause air froid, pas simple observation du froid.',
'D029554':'JP ラセンの像 statuette spirale, harmonisée Statuette d’or I132 plutôt que item vague anglais.',
'D029598':'Phrase JP mer fendue/évanouissement répartie avec0295D8 selon cadres anglais.',
'D0295D8':'Suite029598 ; JP acquiert compréhension ET parole humaines.',
'D0296A8':'JP nom Blue absent du cadre anglais : aucune commande réintroduite sans preuve native dédiée.',
'D0296F4':'JP jeu 船酔い/クジラよい : mal de mer/mal de baleine, pas seulement trajet difficile.'}
base=base[:a]+'rows='+repr(rows)+'\n'+base[b:];a=base.index('notes=');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'notes='+repr(notes)+'\n'+base[b:]
base=base.replace('batch51','batch52').replace('dialogue_batch_epreuve_illusion','dialogue_batch_baleine')
Path('work/translate_dialogues52.py').write_text(base,encoding='utf-8')
