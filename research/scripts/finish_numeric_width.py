import sys,json
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sys.path.insert(0,str(r.resolve()));import thg_codec as c,thg_project as p
f=r/'projet_fr.json';v=json.loads(f.read_text(encoding='utf-8'));rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom)
for e in v['entries']+v['assets']:
 if '<F8:04' not in e.get('french',''):continue
 if e['id']=='D1901F6':e['french']='Hohiii ! <F8:04035E0170> Giv.';e['note']+=' Formule raccourcie pour réserver huit chiffres dans le cadre natif sur une ligne.'
 if e['family']=='events':
  old=e['french'];e['french']=p.wrap_dialogue(old,rom,font);p.validate_translation(e,rom,font)
  if old!=e['french']:e['note']+=' Mise en lignes adaptée à la largeur maximale des nombres natifs.'
 else:p.validate_asset(e,rom,font)
f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=Path('work/check_project.py');s=f.read_text(encoding='utf-8');needle="rejection('Dynamic player names count toward menu width'";pos=s.index(needle);s=s[:pos]+"rejection('Five-digit numeric values count toward combat message width',asset_mutation('C023.message',french='M'*23+'<F8:04022C1900>'))\n"+s[pos:];f.write_text(s,encoding='utf-8')
