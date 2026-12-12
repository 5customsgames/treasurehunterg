import json,sys
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');f=r/'jp_characters.json';d=json.loads(f.read_text(encoding='utf-8'));chars={'1DB':'重','2F3':'器'}
for k,v in chars.items():assert d['characters'].get(k,v)==v,(k,d['characters'].get(k))
d['characters'].update(chars);f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');sys.path.insert(0,str(r.resolve()));import thg_codec as c,thg_project as p
f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom)
for x in project['entries']+project['assets']:
 for k,v in chars.items():x['japanese']=x.get('japanese','').replace('<J:'+k+'>',v)
 if x['id']=='D0EEB41':x['french']=p.wrap_dialogue("Je me sens si lourd ! Impossible d'approcher Stonehenge.",rom,font);p.validate_translation(x,rom,font)
 if x['id']=='D0FEC1B':x['french']="Mon corps s'alourdit !";p.validate_translation(x,rom,font);x['note']=x['note'].replace('corps qui se raidit','corps qui s’alourdit')
 if x['id'] in ['D0EEB41','D0FEC1B']:x['note']+=' Glyphe1DB lu : 重, poids/lourdeur, et non rigidité.'
f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
base=Path('work/translate_dialogues42.py').read_text(encoding='utf-8');a=base.index('rows={');b=base.index("f=r/'projet_fr.json'",a)
rows='''rows={
'D1963DD':"Papa... Mais Papa... Papaaa !",
'D196408':"<F8:0C01> ! Tais-toi !",
'D19641C':"Mais Papa... Papa... Bouhouhou ! Papaaa !",
'D19644F':"<F8:0C01> ! Ne pleure pas ! Je t'en prie, ne pleure plus...",
'D19647D':"Avec sa chance insolente, il s'en sortira. Ne pleurez pas.",
'D19649C':"Ne vous inquiétez pas.",
'D1964A4':"À la tour de Babel, l'explosion était terrible,",
'D1964C8':"mais il a survécu, blessé.",
'D1964CF':"Un aventurier comme lui s'en sortira.",
'D1964ED':"Ne pleurez pas, tous les deux.",
'D196516':"Oukikiii !",
'D196526':"Trop lourd ! L'Oiseau de fer est trop lourd !",
'D196549':"Lourd ? Pourquoi ?",
'D19655C':"En le réparant, j'ai ajouté toutes sortes d'appareils !",
'D196596':"Le manche !",
'D1965A8':"Je tire !",
'D1965BA':"Le geai est KO !",
'D1965DA':"Zut ! Le manche",
'D1965E9':"s'est arraché !",
'D1965F5':"Quoooi !?",
'D19660C':"Oukikikikiii !?",
'D19661E':"Ça m'éblouit !",
'D19662F':"Mais que se passe-t-il !?",
'D196648':"Frérot ! L'Oopart de Papa brille !",
'D19666C':"Qu'est-ce que c'est ? Peu importe ! Utilisez-le !",
'D1966AE':"Vite, utilisez cet Oopart !",
'D1966E3':"La Pierre de voix a parlé !",
'D19672A':"Oh ! La gravité diminue ! Nous pouvons voler !",
'D19674C':"Oukikiii !!!",
'D19676B':"On vole !",
}
'''
base=base[:a]+rows+base[b:];a=base.index('notes={');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'''notes={
'D19647D':'Phrase répartie avec 19649C ; chance exceptionnelle du père.',
'D19649C':'Suite de 19647D ; source JP commune.',
'D1964A4':'Phrase répartie avec 1964C8 ; a survécu à l’explosion avec des blessures seulement.',
'D1964C8':'Suite de 1964A4 ; source JP commune.',
'D1964CF':'Phrase répartie avec 1964ED.',
'D1964ED':'Suite de 1964CF ; source JP commune.',
'D19655C':'JP appareils ajoutés en réparant, cause de l’excès de poids.',
'D1965BA':'カケス : geai, pas perroquet. のびてる : à plat/KO, pas devenu fou.',
'D1965DA':'Phrase répartie avec 1965E9.',
'D1965E9':'Suite de 1965DA ; source JP commune.',
'D1966E3':'こえのいし : Pierre de voix, harmonisé avec I135, pas pierre étrange générique.'}
'''+base[b:];base=base.replace('batch42','batch43').replace('dialogue_batch_depart_oiseau','dialogue_batch_vol_pierre');Path('work/translate_dialogues43.py').write_text(base,encoding='utf-8')
