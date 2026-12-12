from pathlib import Path
import json
p=Path('outputs/treasure_hunter_fr/projet_fr.json');v=json.loads(p.read_text(encoding='utf-8'))
for row in v['assets']:
 if row['id'] in ('T002.message','T003.message'):row.update(french={'T002.message':'Traduction Française','T003.message':'5CUSTOMS'}[row['id']],status='draft')
p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
