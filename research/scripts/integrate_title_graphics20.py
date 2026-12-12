from pathlib import Path
p=Path('outputs/treasure_hunter_fr/thg_project.py');s=p.read_text(encoding='utf-8').replace('import thg_places','import thg_places\nimport thg_title',1).replace('+thg_places.entries(rom,jp)\n','+thg_places.entries(rom,jp)+thg_title.entries(rom)\n').replace('+thg_places.entries(rom)\n','+thg_places.entries(rom)+thg_title.entries(rom)\n')
s=s.replace('def validate_asset(row,rom,font):\n', 'def validate_asset(row,rom,font):\n    if row.get("family")=="title_graphics":return thg_title.validate_text(row["id"],row["french"],rom)\n')
s=s.replace("'compressed_tilemap','compressed_places'):continue", "'compressed_tilemap','compressed_places','compressed_title'):continue")
anchor="    places=[row for row in selected_assets if row.get('family')=='place_labels']";assert anchor in s
s=s.replace(anchor,"""    titles=[row for row in selected_assets if row.get('family')=='title_graphics']
    if titles:
        packed,used_size=thg_title.build(rom,titles)
        start=thg_title.RESOURCE;length=thg_title.COMPRESSED_SIZE
        if any(start<p+n and start+length>p for p,n in protected_writes):
            raise ValueError('Chevauchement de la ressource graphique du titre.')
        result[start:start+length]=packed;protected_writes.append((start,length))
        for row in titles:
            changes.append(dict(id=row['id'],family=row['family'],resource=start,compressed_bytes=used_size,widths=compiled_assets[row['id']][1]))
            if row.get('status')!='reviewed':warnings.append(f"{row['id']} : traduction non marquée relue.")
"""+anchor)
s=s.replace("not in ('menu_graphics','place_labels')", "not in ('menu_graphics','place_labels','title_graphics')")
s=s.replace('graphics_translated=0,places_translated=0,', 'graphics_translated=0,title_translated=0,places_translated=0,')
s=s.replace("graphics_translated=counts['menu_graphics'],", "graphics_translated=counts['menu_graphics']+counts['title_graphics'],title_translated=counts['title_graphics'],")
p.write_text(s,encoding='utf-8')
p=Path('outputs/treasure_hunter_fr/thg_editor.py');s=p.read_text(encoding='utf-8').replace("'menu_graphics','place_labels')", "'menu_graphics','place_labels','title_graphics')")
s=s.replace('            if row.get("family")=="menu_graphics":', '            if row.get("family")=="title_graphics":\n                self.validation.set(f"Titre : {widths[0]} px / 64 · police graphique française.");return\n            if row.get("family")=="menu_graphics":')
p.write_text(s,encoding='utf-8')
