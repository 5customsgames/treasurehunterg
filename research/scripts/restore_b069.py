from pathlib import Path
import json,shutil
f=Path('outputs/treasure_hunter_fr/thg_project.py');s=f.read_text(encoding='utf-8');needle="    if special_tokens(row['english'])!=special_tokens(row['french']):";assert needle in s
s=s.replace(needle,"""    restored_b069=(row.get('id')=='B069.name' and row.get('raw_hex')=='1b4b163731ff'
                   and row.get('offset')==1467109 and rom[1467109:1467115]==bytes.fromhex('1b4b163731ff')
                   and special_tokens(row['french'])==['<F8:0C00>'])
    if special_tokens(row['english'])!=special_tokens(row['french']) and not restored_b069:""",1);f.write_text(s,encoding='utf-8')
f=f.parent/'projet_fr.json';v=json.loads(f.read_text(encoding='utf-8'));shutil.copyfile(f,'work/projet_fr_before_b069_restore.json');e=next(e for e in v['assets'] if e['id']=='B069.name');assert not e['french'];e.update(french='J. <F8:0C00>',status='draft');e['note']+=' Commande JP du héros restaurée après diagnostics natifs F8:10 avec Red et ALICE ; vrai combat encore à vérifier.';f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=Path('work/check_project.py');s=f.read_text(encoding='utf-8');pos=s.index("rejection('Forged asset pointer metadata");s=s[:pos]+"rejection('Dynamic enemy alias rejects another actor',asset_mutation('B069.name',french='J. <F8:0C01>'))\nrejection('Dynamic enemy alias rejects duplicated commands',asset_mutation('B069.name',french='<F8:0C00><F8:0C00>'))\n"+s[pos:];f.write_text(s,encoding='utf-8')
