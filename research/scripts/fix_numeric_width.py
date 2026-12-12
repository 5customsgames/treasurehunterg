from pathlib import Path
import sys,json,shutil
r=Path('outputs/treasure_hunter_fr');f=r/'thg_project.py';s=f.read_text(encoding='utf-8');needle='            i+=1+COMMAND_LENGTH[sub];continue';assert needle in s
s=s.replace(needle,'''            if sub==0x04:
                # Native84:E565 dispatches widths: modes0/1 read8bits,
                # mode2 reads16bits, mode3 reads24bits, then decimal BCD.
                mode=raw[i+1]
                digits={0:3,1:3,2:5,3:8}.get(mode)
                if digits is None:raise ValueError('Mode numérique natif inconnu.')
                widths[-1]+=digits*max(glyph_width(rom,g,font) for g in range(1,11))
'''+needle);f.write_text(s,encoding='utf-8')
sys.path.insert(0,str(r.resolve()));import thg_codec as c,thg_project as p
f=r/'projet_fr.json';v=json.loads(f.read_text(encoding='utf-8'));shutil.copyfile(f,'work/projet_fr_before_numeric_width.json');rom=c.load_rom('work/roms/en.sfc')[1];font=c.french_font(rom)
for e in v['entries']+v['assets']:
 if '<F8:04' not in e.get('french',''):continue
 if e['family']=='events':
  old=e['french'];e['french']=p.wrap_dialogue(old,rom,font);p.validate_translation(e,rom,font)
  if old!=e['french']:e['note']+=' Mise en lignes adaptée à la largeur maximale des nombres natifs.';print(e['id'],repr(e['french']))
 else:p.validate_asset(e,rom,font)
f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=Path('work/check_project.py');s=f.read_text(encoding='utf-8');needle="rejection('Dynamic player names count toward menu width'";pos=s.index(needle);s=s[:pos]+"rejection('Five-digit numeric values count toward combat message width',asset_mutation('C023.message',french='M'*23+'<F8:04022C1900>'))\n"+s[pos:];f.write_text(s,encoding='utf-8')
