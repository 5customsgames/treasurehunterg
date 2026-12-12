from pathlib import Path
base=Path('work/translate_dialogues41.py').read_text(encoding='utf-8');a=base.index('rows={');b=base.index("f=r/'projet_fr.json'",a)
rows='''rows={
'D19548D':"Fous ! Vous ne survivriez pas à une explosion en vol ! Mes inventions ratent toujours...",
'D1954C7':"Et je n'ai rien vérifié !",
'D1954E3':"Mais un échec reste un échec !",
'D195500':"Voler ? Quelle insouciance !",
'D195519':"Sans doute, mais...",
'D19552B':"Vous êtes encore plus fous que moi, on dirait !",
'D19555F':"Voilà comment ça s'installe !",
'D1956BB':"Et l'Oiseau de fer ? On l'abandonne ?",
'D1956D8':"Tu nous l'as toujours dit.",
'D1956FB':"On ne peut rien faire si l'on craint l'échec !",
'D19575A':"Le roi démon !",
'D19576B':"<F8:0C00> ! <F8:0C01> ! Voici le dernier Oopart.",
'D1957BB':"Partez au pays de l'Arbre-Monde. Les sept Ooparts sont les outils que les Anciens ont créés pour s'y rendre !",
'D1957EE':"Les sept Ooparts vous guideront vers l'Arbre-Monde !",
'D19580C':"Je vaincrai le roi démon. Vous, foncez vers l'Arbre-Monde !",
'D19582D':"Trouvez l'orbe libérateur à l'Arbre-Monde et délivrez les fées !",
'D19585E':"Pourquoi dire une évidence pareille ? Tu t'es cogné la tête ?",
'D19587F':"Partez, vite ! Volez !",
'D19589A':"Roi démooon !",
'D1958C7':"Du feu, dis-tu !? Grrr !",
'D19591E':"Mais il peut déjà voler, non ?",
'D195938':"Il est des nôtres, maintenant. Il volera, et nous volerons avec lui !",
'D195979':"Papa ? Tu viens aussi, hein !?",
'D195991':"Papa ! Je suis ton fils !",
'D1959AB':"Compris, Papa !",
'D1959EC':"Youpi ! On vole ! On vole dans le ciel !",
'D195A5F':"Allons-y ! Le monde est plein d'aventures !",
'D195AA7':"Oukikiii !",
'D195B36':"CATASTROPHE ! CATASTROPHE !",
'D1962CE':"On s'est enfuis de justesse, mais l'appareil brûle trop pour voler !",
}
'''
base=base[:a]+rows+base[b:];a=base.index('notes={');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'''notes={
'D19548D':'Phrase répartie avec 1954C7 ; ses inventions échouent et l’appareil n’est pas encore vérifié.',
'D1954C7':'Suite de 19548D ; source JP commune.',
'D195500':'JP reproche l’insouciance du projet de vol, pas injonction de ne pas embarquer.',
'D19555F':'JP explique comment installer le dispositif, pas simple acceptation de partir.',
'D19582D':'Orbe libérateur cohérent avec F8A12, dénomination condensée de 解放球.',
'D195938':'JP Oiseau de fer devenu compagnon du groupe, personnification conservée.',
'D1962CE':'JP appareil en flammes ne pouvant voler, pas corps d’un personnage.'}
'''+base[b:];base=base.replace('batch41','batch42').replace('dialogue_batch_incendie_labo','dialogue_batch_depart_oiseau');Path('work/translate_dialogues42.py').write_text(base,encoding='utf-8')
