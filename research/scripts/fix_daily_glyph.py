import json
from pathlib import Path
f=Path('outputs/treasure_hunter_fr/jp_characters.json');d=json.loads(f.read_text(encoding='utf-8'));d['characters']['284']='毎';f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=Path('work/update_mountain_mio.py');s=f.read_text(encoding='utf-8-sig').replace('深屋盛愛然探検迫痛準','深屋盛毎然探検迫痛準');f.write_text(s,encoding='utf-8')
