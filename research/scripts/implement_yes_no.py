import json,shutil,sys
from pathlib import Path
r=Path('outputs/treasure_hunter_fr')
for name in ['thg_project.py','projet_fr.json']:shutil.copyfile(r/name,Path('work')/('before_choice_'+name))
f=r/'thg_project.py';s=f.read_text(encoding='utf-8').replace('for index in range(31):','for index in range(33):').replace('{29:0x1d48a,30:0xe7d8a}[index]','{29:0x1d48a,30:0xe7d8a,31:0x1b75da,32:0x1b7620}[index]').replace('if jp is not None and pointer is not None:\n            jp_offset=0x10000+struct.unpack_from(\'<H\',jp,pointer)[0]','if jp is not None and (pointer is not None or index>=31):\n            jp_offset=offset if index>=31 else 0x10000+struct.unpack_from(\'<H\',jp,pointer)[0]').replace("30:'Destinataire du don'}.get", "30:'Destinataire du don',31:'Choix Oui/Non (routine A)',32:'Choix Oui/Non (routine B)'}.get").replace("build_support='native_dictionary',active=index!=0", "build_support='choice_stream' if index>=31 else 'native_dictionary',active=index!=0")
needle="    widths=encoded_widths(raw,rom,font)\n    if len(widths)!=1:"
s=s.replace(needle,"""    if row.get('build_support')=='choice_stream':
        parts=raw.split(b'\\xf8\\x00')
        if len(parts)!=2 or any(b'\\x00' in part for part in parts):
            raise ValueError(f"{row['id']} : conserver deux choix sur une ligne chacun.")
        widths=[encoded_widths(part,rom,font)[0] for part in parts]
        if max(widths)>48:raise ValueError(f"{row['id']} : choix trop large (maximum 48 pixels).")
        if len(raw)>240:raise ValueError('Choix trop long pour le tampon.')
        return raw,widths
    widths=encoded_widths(raw,rom,font)
    if len(widths)!=1:""")
s=s.replace("'english','references','controls','active'):","'english','references','controls','active','build_support'):")
s=s.replace("    for row in selected_assets:\n        raw,widths=compiled_assets", "    for row in selected_assets:\n        if row.get('build_support')=='choice_stream':continue\n        raw,widths=compiled_assets")
s=s.replace("    short={}\n    for row in selected:","    stream_rows=selected+[e for e in selected_assets if e.get('build_support')=='choice_stream']\n    short={}\n    for row in stream_rows:")
s=s.replace("    for row in selected:\n        if any(row['offset']", "    for row in stream_rows:\n        if any(row['offset']")
s=s.replace("        raw,widths=validate_translation(row,rom,font)\n        if row['length']<3:","        raw,widths=compiled_assets[row['id']] if row.get('build_support')=='choice_stream' else validate_translation(row,rom,font)\n        if row['length']<3:")
f.write_text(s,encoding='utf-8');sys.path.insert(0,str(r.resolve()));import thg_codec as c,thg_project as p
rom=c.load_rom('work/roms/en.sfc')[1];jp=c.load_rom('work/roms/jp.sfc',True)[1];chars=json.loads((r/'jp_characters.json').read_text(encoding='utf-8'))['characters'];f=r/'projet_fr.json';project=json.loads(f.read_text(encoding='utf-8'));assets=p.menu_entries(rom,jp,chars)[31:]
for row in assets:row.update(french='Oui<F8:00>Non',status='draft',note='Choix natif observé dans le lecteur B6:F5DA (seconde copie B6:F620). F8:00 sépare les options. FE doit être conservé, avec les commandes suivantes. Oui reste index zéro ; Non index un.')
project['assets'].extend(assets);f.write_text(json.dumps(project,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=Path('work/check_editor.py');s=f.read_text(encoding='utf-8').replace("('menus',31)","('menus',33)");f.write_text(s,encoding='utf-8')
f=Path('work/check_project.py');s=f.read_text(encoding='utf-8');needle="record('The Great Meteo source terminator is never reused as free space')";s=s.replace(needle,needle+'''
for ident in ['M031.message','M032.message']:
    choice=assets[ident];end=choice['offset']+choice['length']-1
    assert base[end]==result[end]==254 and inline_event_end(result,choice['offset'])==end
    assert result[end+1:end+12]==base[end+1:end+12]
    assert expand(result,choice['offset'])==c.encode('Oui<F8:00>Non')
record('Both native yes/no streams preserve FE, the option separator and following events')
''');s=s.replace("rejection('Unsupported characters are rejected'", "rejection('Choice labels exceeding their popup width are rejected',asset_mutation('M031.message',french='MMMMMMMMMM<F8:00>Non'))\nrejection('Unsupported characters are rejected'");f.write_text(s,encoding='utf-8')
