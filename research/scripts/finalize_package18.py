from pathlib import Path
import json,hashlib,zipfile
r=Path('outputs/treasure_hunter_fr');f=r/'LIRE_MOI.txt';s=f.read_text(encoding='utf-8');s=s.replace('État du 3 décembre 2026.','État du 5 décembre 2026.',1);needle='  - 32 messages natifs';a=s.index(needle);s=s[:a]+'  - 66 messages de combat (états, gains, butin, apprentissage) ;\n'+s[a:];needle='- Lieux :';a=s.index(needle);s=s[:a]+'- Messages de combat : 66 textes séparés du bestiaire et des dialogues.\n'+s[a:];f.write_text(s,encoding='utf-8')
f=r/'etat_projet.json';d=json.loads(f.read_text());d['date_client']='2026-12-05';f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=r/'manifest_files.json';m=json.loads(f.read_text());m={n:hashlib.sha256((r/n).read_bytes()).hexdigest() for n in m};f.write_text(json.dumps(m,indent=2)+'\n',encoding='utf-8')
with zipfile.ZipFile(r/'Atelier_Treasure_Hunter_FR_alpha18.zip','w',zipfile.ZIP_DEFLATED) as z:
 for n in list(m)+['manifest_files.json']:z.write(r/n,n)
with zipfile.ZipFile(r/'Atelier_Treasure_Hunter_FR_alpha18.zip') as z:z.extractall('work/package_check_alpha18')
s=Path('work/verify_package_alpha17.py').read_text(encoding='utf-8').replace('alpha17','alpha18');Path('work/verify_package_alpha18.py').write_text(s,encoding='utf-8')
