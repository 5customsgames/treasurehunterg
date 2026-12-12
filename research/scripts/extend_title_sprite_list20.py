from pathlib import Path
import json
p=Path('outputs/treasure_hunter_fr/thg_project.py');s=p.read_text(encoding='utf-8');anchor='    near_menu=NearAllocator(rom,0x18000,source_spans)';assert anchor in s;s=s.replace(anchor,anchor+"\n    near_title=NearAllocator(rom,0x28000,source_spans+[(e['offset'],e['offset']+e['length']) for e in rows])")
anchor="    if titles:\n        packed,used_size=thg_title.build(rom,titles)";assert anchor in s
s=s.replace(anchor,"""    if titles:
        descriptor_body=None
        if thg_title.needs_extension(rom,titles):
            descriptor=thg_title.extended_descriptor(rom);descriptor_body=near_title.allocate(len(descriptor))
            result[descriptor_body:descriptor_body+len(descriptor)]=descriptor
            pointer=pc_to_cpu(descriptor_body)&0xffff
            result[thg_title.POINTER_LOW]=pointer&255;result[thg_title.POINTER_HIGH]=pointer>>8
            protected_writes.extend([(descriptor_body,len(descriptor)),(thg_title.POINTER_LOW,1),(thg_title.POINTER_HIGH,1)])
        packed,used_size=thg_title.build(rom,titles)""")
s=s.replace("resource=start,compressed_bytes=used_size,widths=compiled_assets[row['id']][1]))\n            if row.get('status')!='reviewed':warnings.append(f\"{row['id']} : traduction non marquée relue.\")\n    places=", "resource=start,compressed_bytes=used_size,descriptor=descriptor_body,widths=compiled_assets[row['id']][1]))\n            if row.get('status')!='reviewed':warnings.append(f\"{row['id']} : traduction non marquée relue.\")\n    places=")
p.write_text(s,encoding='utf-8')
p=Path('outputs/treasure_hunter_fr/thg_editor.py');s=p.read_text(encoding='utf-8').replace('px / 64 · police graphique française.', 'px / 96 · police graphique française.');p.write_text(s,encoding='utf-8')
p=Path('outputs/treasure_hunter_fr/projet_fr.json');v=json.loads(p.read_text(encoding='utf-8'))
for row in v['assets']:
 if row['id']=='T000.message':row.update(french='NOUVEAU JEU',status='draft')
 if row['id']=='T001.message':row.update(french='CONTINUE',status='draft')
 if row['family']=='title_graphics':row['note']='Une ligne de96 pixels maximum. Extension native à six sprites pour les libellés de plus de64 pixels. CONTINUE garde son dessin original ; le curseur et les crédits restent intacts.'
p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
