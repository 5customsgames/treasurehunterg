import json
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');f=r/'jp_characters.json';d=json.loads(f.read_text(encoding='utf-8'));chars={'2E8':'民','2EB':'蛇','2ED':'予','2EE':'測','2EC':'総','298':'攻','299':'撃','2A7':'解','2A8':'放','2E9':'裂','2EA':'洪','2EF':'植'}
for k,v in chars.items():assert d['characters'].get(k,v)==v,(k,d['characters'].get(k))
d['characters'].update(chars);f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');f=r/'projet_fr.json';p=json.loads(f.read_text(encoding='utf-8'))
for x in p['entries']+p['assets']:
 for k,v in chars.items():x['japanese']=x.get('japanese','').replace('<J:'+k+'>',v)
f.write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
base=Path('work/translate_dialogues21.py').read_text(encoding='utf-8');a=base.index('rows={');b=base.index("f=r/'projet_fr.json'",a)
rows='''rows={
'D0F869F':"Les distorsions du monde ?",
'D0F86AC':"C'était lorsque les monstres ressuscités par les ténèbres",
'D0F86C9':"nous ont attaqués.",
'D0F86D1':"Tu parles de la Grande Guerre ?",
'D0F86E4':"Certains l'appellent ainsi. La terre fut dévastée",
'D0F8709':"et les monstres massacrèrent les gens.",
'D0F8710':"Nous, les Atlantes, savions maîtriser",
'D0F872E':"l'énergie de la terre.",
'D0F8735':"Stonehenge, les pyramides et les statues géantes nous permettaient",
'D0F8756':"de manipuler cette énergie pour animer les statues,",
'D0F875D':"faire voler des vaisseaux et sceller les monstres.",
'D0F8774':"Mais nous avons modifié l'énergie terrestre",
'D0F8797':"trop vite et trop brutalement.",
'D0F879E':"Nous avons provoqué une distorsion de l'espace : le phénomène de Hilhaide.",
'D0F87CA':"L'espace se déchira. Des inondations survinrent. Le Serpent-Monde Jormungand s'éveilla",
'D0F87F8':"et les monstres lancèrent une offensive générale.",
'D0F8810':"L'Atlante Noé avait prévu la catastrophe.",
'D0F882A':"À bord de l'Oiseau de fer, il gagna l'Arbre-Monde pour demander l'aide des fées.",
'D0F884D':"Avec l'aide des Gardiens, six fées scellèrent",
'D0F8875':"le Serpent-Monde.",
'D0F887C':"Mais les distorsions de l'espace étaient déjà incontrôlables.",
'D0F889C':"Le continent d'Atlantis sombra dans une immense distorsion, pareille à un tsunami.",
'D0F88C2':"Des humains, mais aussi des bêtes, des plantes...",
'D0F88EA':"Tout fut emporté.",
'D0F88F1':"Dans cette distorsion, ils se tordirent, se déformèrent et fusionnèrent.",
'D0F8916':"Les êtres qui vivent ici sont nés de ces fusions.",
'D0F893D':"Elle raconte des choses trop compliquées !",
'D0F8958':"Pardon, <F8:0C01>. Prends cette Plume Völund.",
'D0F89A3':"Le roi démon veut réveiller le Serpent-Monde Jormungand.",
'D0F89CC':"Sur les six fées, cinq ont déjà été scellées.",
'D0F89F6':"Avant que la dernière fée ne soit scellée,",
'D0F8A12':"vous devez trouver l'orbe de libération au pays de l'Arbre-Monde et délivrer les fées...",
'D0F8A3E':"Vous avez surmonté tant d'épreuves pour parvenir jusqu'ici.",
'D0F8A65':"Vous saurez sauver le monde",
'D0F8A88':"de cette nouvelle grande guerre...",
}
'''
base=base[:a]+rows+base[b:];a=base.index('notes={');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'''notes={
'D0F86AC':'Phrase répartie avec F86C9 ; monstres au pluriel, pas seulement une bête.',
'D0F86C9':'Suite de F86AC ; source JP commune.',
'D0F8709':'Suite de F86E4 ; source JP commune.',
'D0F872E':'Suite de F8710 ; source JP commune.',
'D0F8756':'Suite de F8735 ; source JP commune.',
'D0F8797':'Suite de F8774 ; source JP commune. Changement excessivement rapide provoqué par les Atlantes, pas modification spontanée.',
'D0F87F8':'JP offensive générale des monstres, pas début de la Grande Guerre explicitement nommé ici.',
'D0F8810':'ノア : Noé, un Atlante ayant prévu la catastrophe, pas invention collective d’un plan de fuite.',
'D0F882A':'JP voyage pour demander de l’aide aux fées, pas s’installer chez les elfes.',
'D0F884D':'JP six fées aidées par les Gardiens ; anglais inverse ces rôles. Suite F8875.',
'D0F8875':'Suite de F884D ; source JP commune.',
'D0F88EA':'Suite de F88C2 ; source JP commune.',
'D0F88F1':'JP êtres vivants déformés et fusionnés, pas îles tournant autour d’un vide.',
'D0F8916':'JP habitants issus de ces fusions, pas formation du monde actuel.',
'D0F8958':'Nom Plume Völund harmonisé avec I136.',
'D0F89CC':'JP cinq fées scellées parmi six, pas cinq Gardiens.',
'D0F89F6':'JP consigne avant le scellement de la dernière fée, pas conséquence explicitement décrite. Suite F8A12.',
'D0F8A12':'解放球 : orbe de libération permettant de délivrer les fées ; pas recherche de la dernière fée.',
'D0F8A3E':'JP épreuves déjà surmontées, pas obstacles futurs.',
'D0F8A65':'JP confiance dans la capacité à sauver le monde, pas menace d’absence d’espoir. Suite F8A88.',
'D0F8A88':'Suite de F8A65 ; source JP commune.'}
'''+base[b:];base=base.replace('batch21','batch22').replace('dialogue_batch_incendie','dialogue_batch_atlantis');Path('work/translate_dialogues22.py').write_text(base,encoding='utf-8')
