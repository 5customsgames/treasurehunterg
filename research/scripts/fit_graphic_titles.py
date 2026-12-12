import json
from pathlib import Path
p=Path('outputs/treasure_hunter_fr/projet_fr.json');v=json.loads(p.read_text(encoding='utf-8'));next(r for r in v['assets'] if r['id']=='G000.message')['french']='Choisir jeu';p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
