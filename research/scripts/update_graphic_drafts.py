from pathlib import Path
import json
p=Path('outputs/treasure_hunter_fr/projet_fr.json');v=json.loads(p.read_text(encoding='utf-8'));old=json.loads(Path('work/project_before_graphics19.json').read_text(encoding='utf-8'));prior={r['id']:r for r in old['entries']+old['assets']}
for row in v['entries']+v['assets']:
 if row['id'] in prior:assert row['french']==prior[row['id']]['french']
for row in v['assets']:
 if row['id'] in ('G000.message','G001.message','G002.message'):
  row.update(french={'G000.message':'Charger jeu','G001.message':'Choisir case','G002.message':'Sauvegarde'}[row['id']],status='draft')
p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('French drafts',sum(bool(r['french']) for r in v['entries']+v['assets']))
