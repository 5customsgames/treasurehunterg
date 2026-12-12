import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');f=r/'projet_fr.json';shutil.copyfile(f,'work/projet_fr_before_medicine_glyph.json');old=json.loads(f.read_text(encoding='utf-8'));f=r/'jp_characters.json';d=json.loads(f.read_text(encoding='utf-8'));assert d['characters']['1D0']=='油';d['characters']['1D0']='薬';f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');sys.path.insert(0,str(r.resolve()));import thg_codec as c,thg_project as p
rom=c.load_rom('work/roms/en.sfc')[1];jp=c.load_rom('work/roms/jp.sfc',True)[1];new=p.refresh_project(old,p.extract_project(rom,jp,d['characters']));assert not new['orphaned_entries'];assert len(new['entries'])==len(old['entries']) and len(new['assets'])==len(old['assets']);by={x['id']:x for x in old['entries']+old['assets']}
for x in new['entries']+new['assets']:
 assert all(x.get(k)==by[x['id']].get(k) for k in ['french','status','note']),x['id']
 if x.get('japanese')!=by[x['id']].get('japanese') and x.get('french'):print(x['id'],x['japanese'])
(r/'projet_fr.json').write_text(json.dumps(new,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
