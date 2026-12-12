from pathlib import Path
p=Path('outputs/treasure_hunter_fr/thg_project.py');s=p.read_text(encoding='utf-8')
def change(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
change('from collections import defaultdict,Counter','from collections import defaultdict,Counter\nimport thg_graphics')
change('+combat_message_entries(rom,jp,kanji)','+combat_message_entries(rom,jp,kanji)+thg_graphics.entries(rom)')
change('+combat_message_entries(rom)\n','+combat_message_entries(rom)+thg_graphics.entries(rom)\n')
change('def validate_asset(row,rom,font):\n','def validate_asset(row,rom,font):\n    if row.get("family")=="menu_graphics":return thg_graphics.validate_text(row["id"],row["french"])\n')
change("if row.get('build_support') in ('choice_stream','far_stream'):continue","if row.get('build_support') in ('choice_stream','far_stream','compressed_tilemap'):continue")
change("    used={v for row in selected+selected_assets for v in encode(row['french']) if v in font}","    graphics=[row for row in selected_assets if row.get('family')=='menu_graphics']\n    if graphics:\n        packed,used_size=thg_graphics.build(rom,graphics)\n        start=thg_graphics.RESOURCE;length=thg_graphics.COMPRESSED_SIZE\n        if any(start<p+n and start+length>p for p,n in protected_writes):\n            raise ValueError('Chevauchement de la ressource graphique de sauvegarde.')\n        result[start:start+length]=packed;protected_writes.append((start,length))\n        for row in graphics:\n            changes.append(dict(id=row['id'],family=row['family'],resource=start,compressed_bytes=used_size,widths=compiled_assets[row['id']][1]))\n            if row.get('status')!='reviewed':warnings.append(f\"{row['id']} : traduction non marquée relue.\")\n    used={v for row in selected+selected_assets if row.get('family')!='menu_graphics' for v in encode(row['french']) if v in font}")
change("menu_translated=counts['menu_messages'],","menu_translated=counts['menu_messages']+counts['menu_graphics'],graphics_translated=counts['menu_graphics'],")
p.write_text(s,encoding='utf-8')
p=Path('outputs/treasure_hunter_fr/thg_editor.py');s=p.read_text(encoding='utf-8');s=s.replace("'abilities','menu_messages')","'abilities','menu_messages','menu_graphics')")
s=s.replace('            measure="choix"', '            if row.get("family")=="menu_graphics":\n                self.validation.set(f"{len(raw)} caractères · {widths[0]} px · police graphique sans accents. La construction vérifie aussi la place après compression.");return\n            measure="choix"')
p.write_text(s,encoding='utf-8')
