import json
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');f=r/'jp_characters.json';d=json.loads(f.read_text(encoding='utf-8'));assert d['characters'].get('352','側')=='側';d['characters']['352']='側';f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');f=r/'projet_fr.json';p=json.loads(f.read_text(encoding='utf-8'))
for x in p['entries']+p['assets']:x['japanese']=x.get('japanese','').replace('<J:352>','側')
f.write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
base=Path('work/translate_dialogues28.py').read_text(encoding='utf-8');a=base.index('rows={');b=base.index("f=r/'projet_fr.json'",a)
rows='''rows={
'D0FFC98':"Qu'y a-t-il ?",
'D0FFCC2':"Bonjour !",
'D0FFCCE':"Oui, je suis soulagé...",
'D0FFCE1':"Mais on se sent un peu seuls...",
'D0FFCF4':"<F8:0C02> n'est plus là...",
'D0FFD14':"J'ai entendu une voix.",
'D0FFD22':"Une voix ?",
'D0FFD28':"Un visiteur, peut-être ?",
'D0FFDFF':"Nous sommes les fils de Papa.",
'D0FFE16':"Peut-être bien. On s'apprête à suivre Papa dans ses folles aventures, après tout.",
'D0FFEB6':"On sait à quoi s'attendre !",
'D0FFEC7':"On y va !!",
'D0FFF21':"Inutile de m'en empêcher !",
'D0FFF33':"Pourquoi dire une évidence pareille ? Tu t'es cogné la tête ?",
'D0FFF55':"Gahahaha ! Bien ! Mais cette aventure sera encore plus rude et plus folle !",
'D0FFF95':"Très bien !",
'D10F491':"Je l'ai vu ! Cet objet est tombé du ciel !",
'D10F4BA':"Des objets tombent du ciel, les monstres pullulent... Mais que devient ce monde !?",
'D10F533':"Halte ! Je suis soldat. La zone est dangereuse. Aucun civil ne peut passer.",
'D10F7F5':"C'était peut-être le vent ?",
'D10F811':"Quel beau ciel.",
'D10F821':"Oui, quel ciel paisible.",
'D10F838':"Comme si Papa allait rentrer à la maison !",
'D10F853':"Même de son vivant, il ne rentrait presque jamais, ce fou d'aventure...",
'D10F880':"Qui est un fou d'aventure !?",
'D10F8AB':"Bien sûr ! Je suis votre père !",
'D10F8CC':"Comment !? Comment as-tu survécu à cette explosion ?",
'D10F907':"Papa ! Tu veux encore faire autre chose !?",
'D10F924':"En dessous ?",
'D10F951':"Tu ne trouves pas ? Le sang de Papa coule décidément dans nos veines.",
}
'''
base=base[:a]+rows+base[b:];a=base.index('notes={');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'''notes={
'D0FFE16':'JP suivent le père dans ses folles aventures, pas interdiction de partir seul adressée au frère.',
'D0FFF33':'JP s’étonne d’une évidence, pas simple incompréhension.',
'D10F491':'JP a vu tomber l’objet, pas nécessairement trouvé pour soi.',
'D10F4BA':'JP liste des phénomènes inquiétants sans affirmer leur ordre causal.',
'D10F838':'JP père qui ne reviendrait pas chez lui, pas maison qu’il aurait trouvée.',
'D10F853':'JP même de son vivant rentrait peu chez lui ; pas mort décrite comme celle d’un aventurier stupide.',
'D10F8AB':'JP affirme être le père des garçons ; anglais remplace ce sens par une plaisanterie.',
'D10F924':'下側 : dessous ; glyph352側 lu directement, pas simple formule de salutation.',
'D10F951':'JP question au frère sur leur sang commun, pas reproche au père de ne pas s’en apercevoir.'}
'''+base[b:];base=base.replace('batch28','batch29').replace('dialogue_batch_brown_ooparts','dialogue_batch_retour_maison');Path('work/translate_dialogues29.py').write_text(base,encoding='utf-8')
