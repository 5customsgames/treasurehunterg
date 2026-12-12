import json,sys
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');f=r/'jp_characters.json';d=json.loads(f.read_text(encoding='utf-8'));d['characters']['1AD']='霊';f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=Path('work/update_babel_characters.py');s=f.read_text(encoding='utf-8-sig');s=s.replace("d['characters']['1B5']='精';", "d['characters']['1B5']='精';d['characters']['1AD']='霊';");f.write_text(s,encoding='utf-8')
