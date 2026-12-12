import json,sys
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()));import thg_codec as c,thg_project as p
f=r/'dialog_source_roots.json';d=json.loads(f.read_text(encoding='utf-8'));assert 0x1932f7 not in d['offsets'];d['offsets']=sorted(d['offsets']+[0x1932f7]);d['fe_evidence']['1932F7']='Laboratory guard dialogue continuation after1932BB; literal EN Toad, JP F8:167F Great Frog. Text follows event0F, FE terminator retained; original scene still to validate.';f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');rom=c.load_rom('work/roms/en.sfc')[1];jp=c.load_rom('work/roms/jp.sfc',True)[1];chars=json.loads((r/'jp_characters.json').read_text(encoding='utf-8'))['characters'];x=next(x for x in p.candidates(rom) if x['offset']==0x1932f7);t,n=c.japanese_view(jp,x['offset'],chars);x.update(japanese=t,jp_raw_hex=jp[x['offset']:x['offset']+n].hex(),jp_alignment='same_offset_candidate',french=p.wrap_dialogue('Une grenouille prodige, et je vous laisse entrer.',rom,c.french_font(rom)),status='draft',note='Suite FE de 1932BB ; le garde exige la grenouille prodige (JP167F), pas une grenouille commune. Scène et échange à vérifier.');p.validate_translation(x,rom,c.french_font(rom));f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));project['entries'].append(x);project['entries'].sort(key=lambda x:x['offset']);f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
base=Path('work/translate_dialogues38.py').read_text(encoding='utf-8');a=base.index('rows={');b=base.index("f=r/'projet_fr.json'",a)
rows='''rows={
'D192DE6':"Celui de la grotte qui a explosé ?",
'D192E0A':"Bienvenue dans mon atelier !!",
'D192E28':"L'atelier de la science,",
'D192E3C':"du mystère et de la beauté !",
'D192E48':"Savez-vous qui je suis ?",
'D192E75':"Le Dr Hello, n'est-ce pas ?",
'D192E90':"Nooon ! Je suis le dernier savant fou du monde, le Dr Hellooo !",
'D192EE1':"Appelez-moi correctement : le dernier savant fou du monde, le Dr Hello !",
'D192F37':"Quel chaos quand l'Oiseau de fer s'est écrasé ici !",
'D192F5C':"Et Papa ?",
'D192F6D':"Votre père ? L'homme dans l'Oiseau de fer ? Il était ici il y a quelques jours. Gravement blessé.",
'D192FA5':"Puis, récemment, il a dit : Je dois me dépêcher ! Et il est parti.",
'D192FCB':"Ses blessures étaient loin d'être guéries. Dans son état... Que lui est-il arrivé ?",
'D192FF1':"Où Papa a-t-il pu aller ?",
'D19300D':"Voyons... Il parlait de la pyramide. Mes propres recherches sur la pyramide...",
'D193058':"Quoi ? Encore un incident !? Au laboratoire, en bas !",
'D19307B':"Allons voir.",
'D1932BB':"Laboratoire du Dr Hello, dernier savant fou du monde. Entrée interdite sans motif valable.",
'D19331F':"Vous n'en avez pas !",
'D193331':"Alors, SUPPRESSION !",
'D19334E':"Passez donc.",
'D19338F':"DR HELLO TRAVAILLE. IL EST OCCUPÉ. PARTEZ.",
'D1933B6':"LA POTION EXTRÊME EST MON ÉNERGIE. APPORTEZ-M'EN UNE ET JE VOUS LAISSE PASSER.",
'D193422':"Potion extrême remise.",
'D19344F':"Alors, pas d'entrée.",
'D193504':"Je suis là pour éliminer ceux qui perturbent les recherches du docteur.",
'D19357B':"Alors, je vais vous éliminer. Héhé !",
'D193596':"Ceux qui s'empressent de dire non sont suspects. Héhé !",
'D1935BA':"Tu calculais ton intérêt ? Qui te croirait ? Héhé !",
'D193623':"Je suiiiiiiiis !",
}
'''
base=base[:a]+rows+base[b:];a=base.index('notes={');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'''notes={
'D192E28':'Phrase répartie avec 192E3C.',
'D192E3C':'Suite de 192E28 ; source JP commune.',
'D192F6D':'JP père présent quelques jours auparavant et gravement blessé ; suite 192FA5 où il repart.',
'D192FA5':'Suite narrative de 192F6D ; source JP propre à ce segment.',
'D193058':'Phrase répartie avec 19307B.',
'D19307B':'Suite de 193058 ; source JP commune.',
'D1932BB':'Suite FE 1932F7 désormais extraite et traduite ; garde demande ensuite grenouille prodige, pas grenouille commune.',
'D1933B6':'JP Potion extrême source d’énergie comme condition de passage. Commandes objet absentes EN, nom lexical conservé.',
'D193596':'JP répondre non avec précipitation est suspect ; pas simple étrangeté du mot non.',
'D1935BA':'JP calcul de l’avantage personnel puis refus de croire, pas simple demande de ce qu’il pensait.'}
'''+base[b:];base=base.replace('batch38','batch39').replace('dialogue_batch_urne_babel','dialogue_batch_atelier_gardes');Path('work/translate_dialogues39.py').write_text(base,encoding='utf-8')
