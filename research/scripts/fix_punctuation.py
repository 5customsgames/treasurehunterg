import json,sys,shutil,re
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
f=r/'projet_fr.json';d=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom);changes=[]
for row in d['entries']:
 if row['french'] and any(re.match(r'^[!?:;]',line) for line in row['french'].splitlines()[1:]):
  before=row['french'];row['french']=p.wrap_dialogue(before,rom,font);p.validate_translation(row,rom,font)
  assert not any(re.match(r'^[!?:;]',line) for line in row['french'].splitlines()[1:]);changes.append(row['id'])
shutil.copyfile(f,'work/projet_fr_before_punctuation_reflow.json');f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('Ponctuation répartie :',changes)
