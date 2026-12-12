import json
from pathlib import Path
p=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'))
for x in p['assets']:
 if x.get('family')=='inventory' and x['kind']=='name':
  print(x['game_id'],x['english'],x['french'])
