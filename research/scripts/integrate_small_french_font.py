from pathlib import Path
import json
p=Path('outputs/treasure_hunter_fr/thg_project.py');s=p.read_text(encoding='utf-8');s=s.replace("source_spans=[(e['offset'],e['offset']+e['length']) for e in asset_source]", "source_spans=[(e['offset'],e['offset']+e['length']) for e in asset_source]+[(thg_places.FONT_RESOURCE,thg_places.FONT_RESOURCE+634)]")
anchor="    if places:\n        packed=thg_places.build(rom,places);body=near_battle.allocate(len(packed))";assert anchor in s
s=s.replace(anchor,"""    if places:
        font_packed=thg_places.build_font(rom);font_body=near_battle.allocate(len(font_packed))
        result[font_body:font_body+len(font_packed)]=font_packed
        struct.pack_into('<H',result,thg_places.FONT_POINTER,pc_to_cpu(font_body)&0xffff)
        protected_writes.extend([(font_body,len(font_packed)),(thg_places.FONT_POINTER,2)])
        packed=thg_places.build(rom,places);body=near_battle.allocate(len(packed))""")
s=s.replace("resource=body,compressed_bytes=len(packed),widths=compiled_assets", "resource=body,compressed_bytes=len(packed),font_resource=font_body,font_compressed_bytes=len(font_packed),widths=compiled_assets");p.write_text(s,encoding='utf-8')
p=Path('outputs/treasure_hunter_fr/thg_editor.py');s=p.read_text(encoding='utf-8').replace('px · police graphique sans accents.\");return','px · petite police française.\");return')
# Target only the location validation message, preserve the big-header font warning.
s=s.replace('lignes : {widths} px · police graphique sans accents.', 'lignes : {widths} px · petite police française.');p.write_text(s,encoding='utf-8')
p=Path('outputs/treasure_hunter_fr/projet_fr.json');v=json.loads(p.read_text(encoding='utf-8'))
replacements={'P002.name':"Forêt\nd'Iraato",'P006.name':'Tour du\nDémon','P009.name':'Château\nNekobaba','P010.name':'Île des\nKoropok.','P022.name':'Machine\nmémoire','P024.name':'Château\nArbre-M.','P025.name':'École de\nFalua','P026.name':'Forêt de\nDahara','P027.name':"Château\nd'Aroshu"}
for row in v['assets']:
 if row['id'] in replacements:row['french']=replacements[row['id']]
 if row['family']=='place_labels':row['note']=row['note'].replace('deux lignes de huit caractères sans accents','deux lignes de huit caractères, accents français et ponctuation ajoutés à la petite police')
p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
