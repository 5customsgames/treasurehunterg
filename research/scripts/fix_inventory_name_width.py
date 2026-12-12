import json,sys,shutil
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()))
import thg_codec as c,thg_project as p
f=r/'projet_fr.json';d=json.loads(f.read_text(encoding='utf-8'));rows={x['id']:x for x in d['entries']+d['assets']};rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom)
changes={'I090.name':('Potion SP D','Potion SP D'),'I101.name':('Fruit véloce','Fruit de vitesse'),'I118.name':('Poupée blessée','Poupée blessée'),'I130.name':('Crist. Goganba','Cristal de Goganba'),'I134.name':('Œil pyramidal','Œil de pyramide'),'B009.name':('Poup.bles.','Poupée blessée')}
shutil.copyfile(f,'work/projet_fr_before_inventory_width_fix.json')
for ident,(short,full) in changes.items():
 row=rows[ident];row.update(french=short,canonical_french=full);p.validate_asset(row,rom,font);row['note']+=' Nom révisé après observation de la zone de 96 pixels dans le vrai inventaire. Nom complet distinct conservé au glossaire.'
row=rows['D0AC566'];row['french']=p.wrap_dialogue(row['french'].replace('poupée meurtrie','poupée blessée'),rom,font);p.validate_translation(row,rom,font)
f.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('Five inventory names shortened or rephrased; doll terminology aligned.')
