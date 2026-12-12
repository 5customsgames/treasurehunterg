from pathlib import Path
p=Path('outputs/treasure_hunter_fr/thg_project.py');s=p.read_text(encoding='utf-8');s=s.replace('import thg_graphics','import thg_graphics\nimport thg_places').replace('+thg_graphics.entries(rom)\n','+thg_graphics.entries(rom)+thg_places.entries(rom,jp)\n',1)
# The build's canonical extraction does not have a Japanese ROM.
old='+combat_message_entries(rom)+thg_graphics.entries(rom)';assert old in s;s=s.replace(old,old+'+thg_places.entries(rom)')
s=s.replace('    if row.get("family")=="menu_graphics":return', '    if row.get("family")=="place_labels":return thg_places.validate_text(row["id"],row["french"])\n    if row.get("family")=="menu_graphics":return')
s=s.replace("('choice_stream','far_stream','compressed_tilemap'):continue", "('choice_stream','far_stream','compressed_tilemap','compressed_places'):continue")
anchor="    used={v for row in selected+selected_assets if row.get('family')!='menu_graphics'"
assert anchor in s
s=s.replace(anchor,"""    places=[row for row in selected_assets if row.get('family')=='place_labels']
    if places:
        packed=thg_places.build(rom,places);body=near_battle.allocate(len(packed))
        result[body:body+len(packed)]=packed
        struct.pack_into('<H',result,thg_places.POINTER,pc_to_cpu(body)&0xffff)
        protected_writes.extend([(body,len(packed)),(thg_places.POINTER,2)])
        for row in places:
            changes.append(dict(id=row['id'],family=row['family'],resource=body,compressed_bytes=len(packed),widths=compiled_assets[row['id']][1]))
            if row.get('status')!='reviewed':warnings.append(f"{row['id']} : traduction non marquée relue.")
    used={v for row in selected+selected_assets if row.get('family') not in ('menu_graphics','place_labels')""")
s=s.replace("graphics_translated=counts['menu_graphics'],", "graphics_translated=counts['menu_graphics'],places_translated=counts['place_labels'],")
p.write_text(s,encoding='utf-8')
p=Path('outputs/treasure_hunter_fr/thg_editor.py');s=p.read_text(encoding='utf-8').replace("'menu_messages','menu_graphics')", "'menu_messages','menu_graphics','place_labels')")
s=s.replace('            if row.get("family")=="menu_graphics":', '            if row.get("family")=="place_labels":\n                self.validation.set(f"Deux lignes de 64 px maximum · lignes : {widths} px · police graphique sans accents.");return\n            if row.get("family")=="menu_graphics":')
s=s.replace("else ('Tous les champs','Noms','Descriptions','Effets en combat','Répliques')", "else ('Tous les champs','Noms') if category=='places' else ('Tous les champs','Noms','Descriptions','Effets en combat','Répliques')")
s=s.replace("'record_pointer':'lié par table'", "'tilemap_index':'lié par table de tuiles','record_pointer':'lié par table'")
p.write_text(s,encoding='utf-8')
