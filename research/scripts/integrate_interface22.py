from pathlib import Path
import json,sys
root=Path('outputs/treasure_hunter_fr')
p=root/'thg_project.py';s=p.read_text(encoding='utf-8');s=s.replace('import thg_title\n','import thg_title\nimport thg_interface\n');s=s.replace('+thg_title.entries(rom)', '+thg_title.entries(rom)+thg_interface.entries(rom)');s=s.replace('    if row.get("family")=="title_graphics":return', '    if row.get("family")=="interface_graphics":return thg_interface.validate_text(row["id"],row["french"])\n    if row.get("family")=="title_graphics":return');s=s.replace("'compressed_places','compressed_title'", "'compressed_places','compressed_title','compressed_interface'")
needle="    titles=[row for row in selected_assets if row.get('family')=='title_graphics']"
block="""    interface=[row for row in selected_assets if row.get('family')=='interface_graphics']
    if interface:
        resources=thg_interface.build(rom,interface)
        for start,packed in resources:
            length=len(packed)
            if any(start<p+n and start+length>p for p,n in protected_writes):
                raise ValueError('Chevauchement de la ressource graphique d’interface.')
            result[start:start+length]=packed;protected_writes.append((start,length))
        for row in interface:
            changes.append(dict(id=row['id'],family=row['family'],resources=[dict(offset=start,compressed_bytes=len(packed)) for start,packed in resources],widths=compiled_assets[row['id']][1]))
            if row.get('status')!='reviewed':warnings.append(f"{row['id']} : traduction non marquée relue.")
"""
assert needle in s;s=s.replace(needle,block+needle);s=s.replace("('menu_graphics','place_labels','title_graphics')", "('menu_graphics','place_labels','title_graphics','interface_graphics')");s=s.replace("graphics_translated=counts['menu_graphics']+counts['title_graphics']", "graphics_translated=counts['menu_graphics']+counts['title_graphics']+counts['interface_graphics'],interface_translated=counts['interface_graphics']");p.write_text(s,encoding='utf-8')
p=root/'thg_editor.py';s=p.read_text(encoding='utf-8').replace("'place_labels','title_graphics')", "'place_labels','title_graphics','interface_graphics')");needle='            if row.get("family")=="place_labels":';s=s.replace(needle,'''            if row.get("family")=="interface_graphics":
                self.validation.set(f"Menu : {widths[0]} px · capitales françaises. La construction vérifie la place après compression.");return
'''+needle);p.write_text(s,encoding='utf-8')
sys.path.insert(0,str(root.resolve()));import thg_interface as ui
rom=Path('work/roms/en.sfc').read_bytes();p=root/'projet_fr.json';data=json.loads(p.read_text(encoding='utf-8'));assert not any(x['id'].startswith('U00') for x in data['assets']);rows=ui.entries(rom)
for row,text in zip(rows,['OBJETS','TALENTS','RÉGLER','QUITTER']):row.update(french=text,status='draft')
data['assets'].extend(rows);p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Integrated four editable main-menu fields')
