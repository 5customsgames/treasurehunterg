import json
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');f=r/'jp_characters.json';d=json.loads(f.read_text(encoding='utf-8'));d['characters'].update({'26C':'葉','36A':'異','36B':'常'});f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=Path('work/update_babel_characters.py');s=f.read_text(encoding='utf-8');s=s.replace("d['characters']['1AD']='霊';", "d['characters']['1AD']='霊';d['characters'].update({'26C':'葉','36A':'異','36B':'常'});");f.write_text(s,encoding='utf-8')
f=r/'projet_fr.json';p=json.loads(f.read_text(encoding='utf-8'));oldnote=' Relecture des glyphes : 実 désigne les fruits spéciaux ; les graines ordinaires タネ restent distinctes. 精霊 signifie esprit, 精神性 psychique, sans sens divin ajouté.'
for x in p['entries']+p['assets']:
 if x['note'].endswith(oldnote):
  x['note']=x['note'][:-len(oldnote)]
  x['note']+= ' 精霊 : esprit invoqué par l’urne, pas l’urne elle-même qui apparaît.' if x['id'] in ['D0AC456','I113.description'] else ' 精神性 : caractère psychique du croc, sans sens divin ajouté.' if x['id']=='D0AC4FD' else ' 実 : fruit spécial ; les graines ordinaires タネ restent distinctes.'
f.write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
