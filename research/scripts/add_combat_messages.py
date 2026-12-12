from pathlib import Path
import shutil,json,sys
r=Path('outputs/treasure_hunter_fr');f=r/'thg_project.py';shutil.copyfile(f,'work/thg_project_before_status_table.py');s=f.read_text(encoding='utf-8');s=s.replace("'places':'Lieux','menus':'Menus','tutorials':'Tutoriels'","'places':'Lieux','menus':'Menus','tutorials':'Tutoriels','combat_messages':'Messages de combat'")
insert='''def combat_message_entries(rom,jp=None,kanji=None):
    """66 bank85 pointers at85:F565; consumer82:C86C..C899 calls VWF84:E30D.

    Index is (WRAM18B4 &7F)-1. These are messages, never enemy names.
    """
    decoder=Decoder(rom);entries=[]
    for index in range(66):
        pointer=0x2f565+index*2
        ptr=struct.unpack_from('<H',rom,pointer)[0]
        if not 0xf5e9<=ptr<=0xfa11:raise ValueError('Table des messages de combat incompatible.')
        offset=0x20000+ptr;decoded=decoder.decode(offset,200)
        if decoded['opaque'] or decoded['terminator']!=255:raise ValueError('Message de combat non décodé.')
        jp_text='';jp_raw=''
        if jp is not None:
            jp_ptr=struct.unpack_from('<H',jp,pointer)[0]
            if not 0xf500<=jp_ptr<0xfc00:raise ValueError('Table japonaise des messages incompatible.')
            jp_offset=0x20000+jp_ptr;jp_text,n=japanese_view(jp,jp_offset,kanji);jp_raw=jp[jp_offset:jp_offset+n].hex()
        entries.append(dict(id=f'C{index:03d}.message',family='menu_messages',category='combat_messages',kind='message',
                            record_id=index,game_id=index+1,pointer_offset=pointer,offset=offset,length=decoded['length'],
                            raw_hex=rom[offset:offset+decoded['length']].hex(),english=decoded['text'],
                            subject='Message de combat '+str(index+1),japanese=jp_text,jp_raw_hex=jp_raw,
                            jp_alignment='record_pointer' if jp_text else 'none',references=decoded['refs'],controls=decoded['controls'],
                            confidence='table_structure',build_support='native_dictionary',active=True,french='',status='todo',
                            note='Lecteur82:C86C table85:F565, affichage84:E30D. Une ligne224px conservatrice ; contexte réel à vérifier.'))
    return entries


'''
pos=s.index('def extract_project(');s=s[:pos]+insert+s[pos:]
s=s.replace('+menu_entries(rom,jp,kanji)','+menu_entries(rom,jp,kanji)+combat_message_entries(rom,jp,kanji)').replace('+menu_entries(rom)\n','+menu_entries(rom)+combat_message_entries(rom)\n')
f.write_text(s,encoding='utf-8')
sys.path.insert(0,str(r.resolve()));import thg_project as p,thg_codec as c
f=r/'projet_fr.json';v=json.loads(f.read_text(encoding='utf-8'));shutil.copyfile(f,'work/projet_fr_before_combat_messages.json');rom=c.load_rom('work/roms/en.sfc')[1];jp=c.load_rom('work/roms/jp.sfc',japanese=True)[1];k=json.loads((r/'jp_characters.json').read_text(encoding='utf-8'))['characters'];fresh=p.refresh_project(v,p.extract_project(rom,jp,k))
old={e['id']:(e.get('french'),e.get('status'),e.get('note')) for e in v['entries']+v['assets']}
assert all(old[e['id']]==(e.get('french'),e.get('status'),e.get('note')) for e in fresh['entries']+fresh['assets'] if e['id'] in old)
assert len(fresh['assets'])==698 and not fresh['orphaned_entries'];f.write_text(json.dumps(fresh,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=Path('work/check_editor.py');s=f.read_text(encoding='utf-8').replace("('menus',33)]","('menus',33),('combat_messages',66)]");f.write_text(s,encoding='utf-8')
print('66 combat messages added; all prior French/status/notes preserved.')
