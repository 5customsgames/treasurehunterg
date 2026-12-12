from pathlib import Path
import sys,json,shutil
root=Path('outputs/treasure_hunter_fr');p=root/'thg_project.py';s=p.read_text(encoding='utf-8');assert 'import thg_inventory_commands' not in s;s=s.replace('import thg_interface\n','import thg_interface\nimport thg_inventory_commands\n')
s=s.replace('+thg_interface.entries(rom)\n','+thg_interface.entries(rom)+thg_inventory_commands.entries(rom,jp)\n',1)
needle='+thg_interface.entries(rom)\n';assert needle in s;s=s.replace(needle,'+thg_interface.entries(rom)+thg_inventory_commands.entries(rom)\n',1)
s=s.replace('def validate_asset(row,rom,font):\n','def validate_asset(row,rom,font):\n    if row.get("family")=="inventory_commands":return thg_inventory_commands.validate_text(row["id"],row["french"])\n')
needle='    near_title=NearAllocator(rom,0x28000,source_spans+[(e[\'offset\'],e[\'offset\']+e[\'length\']) for e in rows])';assert needle in s;s=s.replace(needle,needle+'''\n    inventory_commands=[row for row in selected_assets if row.get('family')=='inventory_commands']
    inventory_spans=source_spans+[(e['offset'],e['offset']+e['length']) for e in rows]+[(thg_inventory_commands.TABLE,thg_inventory_commands.SOURCE_END)]
    near_inventory=NearAllocator(rom,0x10000,inventory_spans)
    near_inventory_font=NearAllocator(rom,thg_inventory_commands.FONT_BANK,inventory_spans)
    inventory_details=None''')
s=s.replace("'compressed_title','compressed_interface')", "'compressed_title','compressed_interface','inventory_command_graphics')")
needle='    allocator=Allocator(rom,[(p,p+0x8000) for p in native.used_banks])';assert needle in s;s=s.replace(needle,'    allocator=Allocator(rom,[(p,p+0x8000) for p in native.used_banks]+([(thg_inventory_commands.FONT_BANK,thg_inventory_commands.FONT_BANK+0x8000)] if inventory_commands else []))')
s=s.replace('    if interface:\n','    if interface or inventory_commands:\n',1)
needle='        resources=thg_interface.build(rom,interface)';assert needle in s;s=s.replace(needle,needle+'''
        if inventory_commands:
            resources,inventory_writes,inventory_details=thg_inventory_commands.build(rom,inventory_commands,resources,near_inventory_font,near_inventory)
            for start,data,label in inventory_writes:
                if any(start<p+n and start+len(data)>p for p,n in protected_writes):
                    raise ValueError('Chevauchement des commandes graphiques d’inventaire : '+label)
                result[start:start+len(data)]=data;protected_writes.append((start,len(data)))
            for row in inventory_commands:
                changes.append(dict(id=row['id'],family=row['family'],widths=compiled_assets[row['id']][1]))
                if row.get('status')!='reviewed':warnings.append(f"{row['id']} : traduction non marquée relue.")''')
s=s.replace("('menu_graphics','place_labels','title_graphics','interface_graphics')", "('menu_graphics','place_labels','title_graphics','interface_graphics','inventory_commands')")
s=s.replace("graphics_translated=counts['menu_graphics']+counts['title_graphics']+counts['interface_graphics']", "graphics_translated=counts['menu_graphics']+counts['title_graphics']+counts['interface_graphics']+counts['inventory_commands'],inventory_commands_translated=counts['inventory_commands']")
s=s.replace('                             changes=changes,font_codes=sorted(used),warnings=warnings,','                             inventory_command_details=inventory_details,near_inventory_allocations=near_inventory.regions,inventory_font_allocations=near_inventory_font.regions,\n                             changes=changes,font_codes=sorted(used),warnings=warnings,')
p.write_text(s,encoding='utf-8')
p=root/'thg_editor.py';s=p.read_text(encoding='utf-8');s=s.replace('import re\n','import re\nimport thg_inventory_commands\n',1).replace("'title_graphics','interface_graphics')", "'title_graphics','interface_graphics','inventory_commands')");needle='            if row.get("family")=="interface_graphics":';assert needle in s;s=s.replace(needle,'''            if row.get("family")=="inventory_commands":
                self.validation.set(f"Action d’inventaire : {widths[0]} px / {thg_inventory_commands.maximum(row['id'])} · police contextuelle, capitales françaises.");return
'''+needle,1);p.write_text(s,encoding='utf-8')
sys.path.insert(0,str(root.resolve()));import thg_inventory_commands as inv
p=root/'projet_fr.json';data=json.loads(p.read_text(encoding='utf-8'));assert not any(row['id'].startswith('V') for row in data['assets']);shutil.copy2(p,'work/projet_fr_before_inventory_commands27.json')
rows=inv.entries(Path('work/roms/en.sfc').read_bytes(),Path('work/roms/jp.sfc').read_bytes())
for row,definition in zip(rows,inv.FIELDS):row.update(french=definition[3],status='draft')
data['assets'].extend(rows);p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('Integrated13 contextual inventory fields into project, builder and editor')
