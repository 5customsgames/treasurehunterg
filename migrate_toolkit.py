from pathlib import Path
import json,shutil
old=Path(r'C:\Users\UniKennY\Documents\Codex\2026-12-01\on-x20');new=Path.cwd();dest=new/'outputs/treasure_hunter_fr';dest.mkdir(parents=True,exist_ok=True)
manifest=json.loads((old/'outputs/treasure_hunter_fr/manifest_files.json').read_text(encoding='utf-8'))
for name in list(manifest)+['manifest_files.json','thg_interface.py','Atelier_Treasure_Hunter_FR_alpha20.zip']:
 source=old/'outputs/treasure_hunter_fr'/name
 if source.exists():shutil.copyfile(source,dest/name)
(new/'assets').mkdir(exist_ok=True);shutil.copyfile(r'G:\Mon Drive\5customs\logo.png',new/'assets/logo_5customs_source.png')
print('Copied working toolkit and original logo to',new)
