from pathlib import Path
import json
p=Path('outputs/treasure_hunter_fr/thg_title.py');s=p.read_text(encoding='utf-8').replace('import thg_places','import thg_places\nimport thg_credits',1)
anchor=")\n\n\ndef source_map(rom):";assert anchor in s;s=s.replace(anchor,")\nCREDIT_FIELDS = (\n    ('T002.message', 0, thg_credits.SOURCE_TEXT, 'Petits crédits : première ligne'),\n    ('T003.message', 1, 'METALHAWK: obsolete', 'Petits crédits : seconde ligne'),\n)\n\n\ndef source_map(rom):",1)
s=s.replace("    if identifier not in {field[0] for field in FIELDS}:", "    if identifier in {field[0] for field in CREDIT_FIELDS}:\n        _, width = thg_credits.layout(rom,text)\n        return text.encode('utf-8'),[width]\n    if identifier not in {field[0] for field in FIELDS}:")
s=s.replace("for index, (identifier, _, english, subject) in enumerate(FIELDS)]", "for index, (identifier, _, english, subject) in enumerate(FIELDS+CREDIT_FIELDS)]")
s=s.replace("note='Libellé en pixels : une ligne de96 pixels maximum, accents français admis. La liste native passe automatiquement de quatre à six sprites si le texte dépasse64 pixels. Le curseur et les crédits sont conservés. Les deux choix sont dessinés avec la même police, même si un seul texte est retouché.')", "note=('Petits crédits centrés : maximum96 pixels, style de la ligne THG English Release repris. Les deux lignes utilisent cette même petite police.' if identifier in {'T002.message','T003.message'} else 'Libellé en pixels : une ligne de96 pixels maximum, accents français admis. Les deux choix partagent la même police.'))")
s=s.replace('def set_pixel(data, row, x, y, value):\n    tile = row * 16 + 2 + x // 8', 'def set_pixel(data, row, x, y, value, column_start=2):\n    tile = row * 16 + column_start + x // 8')
s=s.replace("return any(layout(rom, row['french'])[1] > 64 for row in selected)", "return any(layout(rom, row['french'])[1] > 64 for row in selected if row['id'] in {f[0] for f in FIELDS})")
s=s.replace("    for identifier, row, english, _ in FIELDS:\n        text =", "    for identifier, row, english, _ in (FIELDS if any(f[0] in by_id for f in FIELDS) else ()):\n        text =")
anchor='    packed = compress_optimal(data)';pos=s.index(anchor,s.index('def build('));s=s[:pos]+"""    if any(field[0] in by_id for field in CREDIT_FIELDS):
        for identifier,row,english,_ in CREDIT_FIELDS:
            text=by_id[identifier]['french'] if identifier in by_id else english
            points,width=thg_credits.layout(rom,text);left=(96-width)//2
            for y in range(8):
                for x in range(96):set_pixel(data,row,x,y,0,column_start=0)
            for x,y in points:set_pixel(data,row,x+left,y,1,column_start=0)
"""+s[pos:]
p.write_text(s,encoding='utf-8')
p=Path('outputs/treasure_hunter_fr/thg_editor.py');s=p.read_text(encoding='utf-8');anchor='            if row.get("family")=="title_graphics":';assert anchor in s;s=s.replace(anchor,anchor+'\n                if row["id"] in ("T002.message","T003.message"):\n                    self.validation.set(f"Crédits : {widths[0]} px / 96 · petite police d’origine, texte centré.");return');p.write_text(s,encoding='utf-8')
