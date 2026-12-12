import json
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');f=r/'jp_characters.json';d=json.loads(f.read_text(encoding='utf-8'));chars={'387':'皮','265':'肉'}
for k,v in chars.items():assert d['characters'].get(k,v)==v,(k,d['characters'].get(k))
d['characters'].update(chars);f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');f=r/'projet_fr.json';p=json.loads(f.read_text(encoding='utf-8'))
for x in p['entries']+p['assets']:
 for k,v in chars.items():x['japanese']=x.get('japanese','').replace('<J:'+k+'>',v)
f.write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');f=Path('work/translate_dialogues38.py');s=f.read_text(encoding='utf-8').replace("Pas de salutations ! L'Oiseau de fer ! J'ai <F8:1689> !","Pas d'ironie ! L'Oiseau de fer ! J'ai <F8:1689> !").replace('JP absence de besoin de salutations, pas ironie ; commande de plume préservée.','皮肉 : ironie, confirmé par lecture des glyphes 387皮265肉 ; commande de plume préservée.');f.write_text(s,encoding='utf-8')
