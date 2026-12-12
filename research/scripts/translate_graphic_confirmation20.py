from pathlib import Path
import json
p=Path('outputs/treasure_hunter_fr/projet_fr.json');v=json.loads(p.read_text(encoding='utf-8'));new={'G004.message':'Confir-\nmer ?','G005.message':'Oui','G006.message':'Non'}
for row in v['assets']:
 if row['id'] in new:row.update(french=new[row['id']],status='draft')
p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
