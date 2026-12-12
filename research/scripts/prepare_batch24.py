import json
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');f=r/'jp_characters.json';d=json.loads(f.read_text(encoding='utf-8'));chars={'2BA':'必','2BB':'要','376':'両','139':'方'}
for k,v in chars.items():assert d['characters'].get(k,v)==v,(k,d['characters'].get(k))
d['characters'].update(chars);f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');f=r/'projet_fr.json';p=json.loads(f.read_text(encoding='utf-8'))
for x in p['entries']+p['assets']:
 for k,v in chars.items():x['japanese']=x.get('japanese','').replace('<J:'+k+'>',v)
x=next(x for x in p['entries'] if x['id']=='D0BDA81');x['french']="Elle ne me sert à rien. Emportez-la pour vous remercier de votre aide.";x['note']=x['note'].replace('不相応 : arme trop prestigieuse pour lui, pas simplement inutile. Objet exact à vérifier dans la scène.','Lecture confirmée des glyphes : 不必要 signifie inutile pour lui ; ancienne interprétation de prestige corrigée. Objet exact à vérifier dans la scène.');f.write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
base=Path('work/translate_dialogues23.py').read_text(encoding='utf-8');a=base.index('rows={');b=base.index("f=r/'projet_fr.json'",a)
rows='''rows={
'D0FA116':"De l'eau !",
'D0FA126':"À ce rythme-là...",
'D0FA13C':"<F8:0C00>, au secours... Glouglou !",
'D0FA196':"(... !?) Qui est là ?",
'D0FA1CE':"(... D'accord ! Peu importe ce qu'il m'arrivera. Alors, je vous en prie !)",
'D0FA6FF':"Merci de nous avoir sauvés, Mio !",
'D0FA718':"Vous êtes adorables ! Ça me fait plaisir que vous m'appeliez Mio.",
'D0FA73B':"Comment nous as-tu trouvés ?",
'D0FA74B':"<F8:0C02> m'a appelée par la voix de son coeur.",
'D0FA770':"Je lui ai proposé de vous sauver si elle devenait mon esclave. Elle a accepté !",
'D0FA7B6':"<F8:0C00>, <F8:0C01>... Protégez <F8:0C03>, je vous en prie...",
'D0FA7EF':"Ahahaha ! Attendez ! Une esclave qui ne m'offre que son corps ne m'intéresse pas.",
'D0FA824':"Moi, je veux son coeur et son corps, tous les deux.",
'D0FA846':"Si tout ça pouvait lui faire éprouver un peu d'affection pour moi, j'en serais ravie.",
'D0FA882':"Ah oui ! En remerciement, <F8:0C02>, laisse-moi aspirer ton énergie.",
'D0FA8AA':"Aspirer mon énergie ?",
'D0FA8B4':"Oui. Regarde bien. Tu ferais peut-être bien de retenir ça.",
'D0FA8D0':"<F8:0C02>, je t'aime ! <F8:16A7> !",
'D0FA919':"Mmm ! Délicieux ! Tu es fatiguée, peut-être ?",
'D0FA939':"Oui, un peu...",
'D0FA951':"Si ce n'est que ça, tu t'en remettras vite.",
'D0FA972':"À bientôt. Ciao !",
'D0FA9A1':"Elle est comme un vent capricieux...",
'D0FAC0B':"Pas le temps de savourer ces retrouvailles émouvantes, on dirait.",
'D0FB99F':"Ça fume...",
'D0FB9E6':"Sans réparation, l'Oiseau de fer ne peut voler. Je vais l'arranger et vous attendre ici.",
'D0FBA35':"Ah oui ! Emportez ceci. Ça vous sera sûrement utile.",
'D0FBA69':"Rapportez-le bien : vous en aurez besoin pour revenir.",
'D0FBAB4':"Attendez ! J'ai encore une autre chose bien utile !",
'D0FBAE0':"Ma graaande invention : la machine de sauvegarde et de soins !",
'D0FBB2A':"Une pression sur le bouton fixé à l'avant de l'Oiseau de fer, et hop ! Sauvegarde et soins ! Quelle machine !",
'D0FBBA0':"Et votre niveau de SP augmente aussi ! Une machine parfaite !",
'D0FBBE5':"Dr Hello, vous êtes génial !",
'D0FBCD1':"TÊTE COGNÉE. ÇA FAIT MAL !",
'D0FBDDD':"Vous avez donc sauvé le monde.",
}
'''
base=base[:a]+rows+base[b:];a=base.index('notes={');b=base.index('for ident,note in notes.items()',a);base=base[:a]+'''notes={
'D0FA1CE':'JP accepte ce qui pourrait lui arriver pour obtenir de l’aide, pas simple compréhension de son devoir.',
'D0FA718':'JP plaisir d’être appelée Mio, pas demande sur la sécurité du groupe.',
'D0FA7EF':'JP esclave offrant seulement son corps jugée inintéressante ; aucune simple annulation déclarée comme plaisanterie.',
'D0FA824':'両方 : les deux, coeur ET corps ; anglais oppose à tort coeur et corps.',
'D0FA846':'JP souhaite être appréciée, pas menace implicite sur une question de temps.',
'D0FA882':'JP demande de laisser aspirer son énergie en remerciement, pas proposition initiale d’enseignement.',
'D0FA919':'JP demande si Rain est fatiguée, pas invitation à goûter.',
'D0FAC0B':'JP absence de temps pour savourer les retrouvailles, pas reproche sur les rencontres répétées.',
'D0FBA69':'必要 : objet nécessaire pour revenir, à rapporter ; aucune promesse de réparation achevée à temps.',
'D0FBB2A':'JP bouton fixé à l’avant de l’Oiseau de fer, pas à l’arrière.',
'D0FBCD1':'JP s’est cogné la tête et a mal ; aucune demande de ne pas encourager le docteur.'}
'''+base[b:];base=base.replace('batch23','batch24').replace('dialogue_batch_temps_piege','dialogue_batch_mio_sauvetage');Path('work/translate_dialogues24.py').write_text(base,encoding='utf-8')
