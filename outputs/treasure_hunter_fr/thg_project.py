"""Contextual dialog catalog and reproducible French IPS builder (prototype)."""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import re
import struct
from collections import defaultdict,Counter
import thg_graphics
import thg_places
import thg_places_banners
import thg_title
import thg_interface
import thg_hud_status
import thg_inventory_commands
import thg_battle_tutorials
import thg_battle_announcements
import thg_battle_banner
import thg_bases
import thg_audit49
import thg_audit55
import thg_audit56
import thg_cine
from thg_codec import (Decoder, load_rom, SOURCE_SHA256, JP_SHA256, japanese_view,
                       encode, special_tokens, french_font, FONT, FR_CODES,
                       pc_to_cpu, cpu_to_pc, glyph_width)


def trace_addresses(paths):
    result=set()
    for path in paths:
        for line in Path(path).read_text().splitlines():
            fields=line.split('\t')
            try:result.add(cpu_to_pc(int(fields[1],16)))
            except (ValueError,IndexError):pass
    return result


def candidates(rom):
    decoder=Decoder(rom);rows=[]
    supplement=Path(__file__).with_name('observed_short_roots.json')
    short_observed=set(json.loads(supplement.read_text(encoding='utf-8'))['offsets']) if supplement.exists() else set()
    roots_file=Path(__file__).with_name('dialog_source_roots.json')
    evidence=json.loads(roots_file.read_text(encoding='utf-8')) if roots_file.exists() else {}
    short_curated=set(evidence.get('reviewed_short_offsets',[]))
    manual_specs=evidence.get('manual_roots',[])
    for event in range(0x300000):
        if rom[event]!=15:continue
        start=event+1
        try:decoded=decoder.decode(start)
        except (ValueError,KeyError,IndexError):continue
        plain=re.sub(r'<[^>]+>','',decoded['text'])
        # This is deliberately labelled a candidate search, not an event disassembler.
        if (sum(ch.isalpha() for ch in plain)<6 and start not in short_observed|short_curated) or decoded['opaque']:continue
        if decoded['terminator'] not in (254,255):continue
        if len(plain)>1500:continue
        rows.append(dict(id=f'D{start:06X}',offset=start,
                         length=decoded['length'],raw_hex=rom[start:start+decoded['length']].hex(),
                         english=decoded['text'],references=decoded['refs'],
                         controls=decoded['controls'],confidence='candidate',
                         japanese='',jp_alignment='none',jp_raw_hex='',
                         french='',status='todo',note=''))
    # An index byte 0F inside a dictionary reference can look like an event marker.
    # A nested candidate ending at the same FF is a suffix, not a second dialog.
    disjoint=[]
    for row in rows:
        if disjoint and row['offset']<disjoint[-1]['offset']+disjoint[-1]['length']:
            continue
        disjoint.append(row)
    if evidence:
        if evidence.get('source_sha256')!=SOURCE_SHA256:
            raise ValueError('Manifeste des répliques incompatible.')
        allowed=set(evidence.get('offsets',[]))
        disjoint=[e for e in disjoint if e['offset'] in allowed]
        manual_rows=[]
        for spec in manual_specs:
            start=int(spec['offset'])
            raw=bytes.fromhex(spec['raw_hex'])
            prefix=bytes.fromhex(spec.get('prefix_hex',''))
            if prefix and (start<len(prefix) or rom[start-len(prefix):start]!=prefix):
                raise ValueError(f'Préfixe de racine manuelle incompatible : {spec.get("id",hex(start))}.')
            if rom[start:start+len(raw)]!=raw:
                raise ValueError(f'Signature de racine manuelle incompatible : {spec.get("id",hex(start))}.')
            decoded=decoder.decode(start,limit=len(raw))
            if decoded['length']!=len(raw) or decoded['terminator']!=int(spec['terminator'],16):
                raise ValueError(f'Terminateur de racine manuelle incompatible : {spec.get("id",hex(start))}.')
            if decoded['text']!=spec['english'] or decoded['opaque']:
                raise ValueError(f'Décodage de racine manuelle incompatible : {spec.get("id",hex(start))}.')
            manual_rows.append(dict(
                id=spec.get('id',f'D{start:06X}'),offset=start,length=decoded['length'],
                raw_hex=raw.hex(),english=decoded['text'],references=decoded['refs'],
                controls=decoded['controls'],confidence=spec.get('confidence','observed'),
                japanese='',jp_alignment='none',jp_raw_hex='',french='',status='todo',
                note=spec.get('note',''),manual_root=True))
        for manual in manual_rows:
            a=manual['offset'];b=a+manual['length']
            if any(a<e['offset']+e['length'] and e['offset']<b for e in disjoint):
                raise ValueError(f'Chevauchement de racine manuelle : {manual["id"]}.')
            disjoint.append(manual)
        disjoint.sort(key=lambda row:row['offset'])
        for previous,current in zip(disjoint,disjoint[1:]):
            if previous['offset']+previous['length']>current['offset']:
                raise ValueError(f'Chevauchement entre racines : {previous["id"]} / {current["id"]}.')
    classification_file=Path(__file__).with_name('dialog_categories.json')
    classifications={}
    if classification_file.exists():
        metadata=json.loads(classification_file.read_text(encoding='utf-8'))
        if metadata['source_sha256']!=SOURCE_SHA256:raise ValueError('Classement des dialogues incompatible.')
        classifications=metadata['categories']
    for row in disjoint:row.update(category=classifications.get(row['id'],'dialogues'),kind='dialog',family='events')
    return sorted(disjoint+thg_battle_tutorials.entries(rom),key=lambda row:row["offset"])


CATEGORIES={'dialogues':'Dialogues','items':'Objets','equipment':'Équipements',
            'key_items':'Objets clés','bestiary':'Ennemis / bestiaire',
            'skills':'Compétences','places':'Lieux','menus':'Menus','tutorials':'Tutoriels','combat_messages':'Messages de combat','hud':'HUD / panneau de statut',
            'credits':'Crédits de fin','intro':'Intro','place_banners':'Lieux en jeu (bannières)'}


CATEGORIES.update(thg_audit49.LABELS)
CATEGORIES.update(thg_audit55.LABELS)
CATEGORIES.update(thg_audit56.LABELS)

def inventory_entries(rom,jp=None,kanji=None):
    """138 records of 15 bytes; three 16-bit text pointers in fixed bank 9C.

    These are real table entries, separate from event dialog candidates.
    Their reinsertion has not yet been validated through the menu renderer.
    """
    decoder=Decoder(rom);entries=[]
    for index in range(138):
        record=0x16ad4+index*15
        pointers=struct.unpack_from('<3H',rom,record)
        if any(p<0xe000 or p==0xffff for p in pointers):raise ValueError('Table des objets incompatible.')
        name_offset=0xe0000+pointers[0]-0x8000
        first=rom[name_offset]
        category='equipment' if 0x4d<=first<=0x58 else 'key_items' if index==0 or index>=127 else 'items'
        decoded_name=decoder.decode(name_offset)['text']
        decoded_name=re.sub(r'<BYTE:([45][0-9A-F])>',r'<ICON:\1>',decoded_name)
        for field,pointer in enumerate(pointers):
            offset=0xe0000+pointer-0x8000;decoded=decoder.decode(offset)
            english=decoded['text']
            if field==0:english=decoded_name
            jp_text='';jp_raw=''
            if jp is not None:
                jp_ptr=struct.unpack_from('<H',jp,record+field*2)[0]
                if 0x8000<=jp_ptr<0xffff:
                    jp_offset=0xe0000+jp_ptr-0x8000
                    try:
                        jp_text,n=japanese_view(jp,jp_offset,kanji);jp_raw=jp[jp_offset:jp_offset+n].hex()
                    except (ValueError,KeyError,IndexError):pass
            entries.append(dict(id=f'I{index:03d}.{("name","description","battle_use")[field]}',
                                family='inventory',category=category,
                                kind=('name','description','battle_use')[field],record_id=index,game_id=index+1,
                                record_offset=record,pointer_offset=record+field*2,
                                offset=offset,length=decoded['length'],
                                raw_hex=rom[offset:offset+decoded['length']].hex(),
                                english=english,subject=decoded_name.strip(),
                                japanese=jp_text,jp_raw_hex=jp_raw,jp_alignment='record_pointer',
                                references=decoded['refs'],controls=decoded['controls'],
                                confidence='table_structure',build_support='native_dictionary',
                                active=not(field==2 and index>=127),
                                french='',status='todo',note=('Champ de combat inutilisé : le pointeur vise un suffixe de description sans rapport.' if field==2 and index>=127 else 'Nom, description et effet séparés. Retouche individuelle même si le texte anglais est partagé.')))
    return entries


def battle_entries(rom,jp=None,kanji=None):
    decoder=Decoder(rom);entries=[]
    for index in range(105):
        pointer_offset=0x166000+index*2
        ptr=struct.unpack_from('<H',rom,pointer_offset)[0]
        offset=0x160000+ptr-0x8000
        if not(0x1660d2<=offset<0x168000):raise ValueError('Table des noms de combat incompatible.')
        decoded=decoder.decode(offset,64)
        if decoded['opaque']:raise ValueError('Nom de combat non décodé.')
        jp_text='';jp_raw=''
        if jp is not None:
            jp_ptr=struct.unpack_from('<H',jp,pointer_offset)[0]
            jp_offset=0x160000+jp_ptr-0x8000
            jp_text,n=japanese_view(jp,jp_offset,kanji)
            jp_raw=jp[jp_offset:jp_offset+n].hex()
        role='summoned_object' if index<10 else 'character' if index<13 else 'placeholder' if index<16 else 'enemy'
        entries.append(dict(id=f'B{index:03d}.name',family='battle_units',category='bestiary',kind='name',
                            battle_role=role,record_id=index,game_id=index+9,pointer_offset=pointer_offset,
                            offset=offset,length=decoded['length'],raw_hex=rom[offset:offset+decoded['length']].hex(),
                            english=decoded['text'],subject=decoded['text'],japanese=jp_text,jp_raw_hex=jp_raw,
                            jp_alignment='record_pointer',references=decoded['refs'],controls=decoded['controls'],
                            confidence='table_structure',build_support='near_pointer',active=role!='placeholder',
                            french='',status='todo',note='Nom de combat : limite de copie de 10 octets confirmée dans les routines 0266A0 et 026E1C. Aucune description de bestiaire inventée.'))
    return entries


def ability_entries(rom,jp=None,kanji=None):
    """40 name/description pairs at 82:F2EA, addressed by item-like IDs 8B..B2.

    The consumer at 0266E6 subtracts 8B and multiplies by four. Repeated slots
    remain explicit; they are not counted as distinct learned abilities.
    """
    decoder=Decoder(rom);entries=[];first_pointer={}
    for index in range(40):
        record=0x172ea+index*4;ptrs=struct.unpack_from('<HH',rom,record)
        if any(p<0xfbf9 or p>=0xfe00 for p in ptrs):raise ValueError('Table des compétences incompatible.')
        name=decoder.decode(0xe0000+ptrs[0]-0x8000,200)['text']
        ability_type='weapon_technique' if index<8 else 'trap' if index<16 else 'magic'
        duplicate=first_pointer.get(ptrs)
        first_pointer.setdefault(ptrs,index)
        for field,ptr in enumerate(ptrs):
            offset=0xe0000+ptr-0x8000;decoded=decoder.decode(offset,240)
            if decoded['opaque']:raise ValueError('Compétence non décodée.')
            jp_text='';jp_raw=''
            if jp is not None:
                jp_ptr=struct.unpack_from('<H',jp,record+field*2)[0]
                if 0x8000<=jp_ptr<0xffff:
                    jp_offset=0xe0000+jp_ptr-0x8000
                    jp_text,n=japanese_view(jp,jp_offset,kanji);jp_raw=jp[jp_offset:jp_offset+n].hex()
            entries.append(dict(id=f'S{index:03d}.{("name","description")[field]}',
                                family='abilities',category='skills',kind=('name','description')[field],
                                ability_type=ability_type,duplicate_of_slot=duplicate,
                                record_id=index,game_id=index+0x8b,record_offset=record,
                                pointer_offset=record+field*2,offset=offset,length=decoded['length'],
                                raw_hex=rom[offset:offset+decoded['length']].hex(),
                                english=decoded['text'],subject=name,japanese=jp_text,jp_raw_hex=jp_raw,
                                jp_alignment='record_pointer',references=decoded['refs'],controls=decoded['controls'],
                                confidence='table_structure',build_support='native_dictionary',active=True,
                                french='',status='todo',note=('Emplacement dupliqué : même source que le slot '+str(duplicate)+'. ' if duplicate is not None else '')+'Nom et effet uniquement ; aucun coût ou paramètre de combat modifié.'))
    return entries


def menu_entries(rom,jp=None,kanji=None):
    """29 message pointers at 82:9F5D, read by 82:9F3A in CPU bank 83.

    Slot zero is a one-character source kept pending analysis. Party help and
    the item-recipient prompt were observed outside this table by the VWF reader.
    """
    decoder=Decoder(rom);entries=[]
    for index in range(33):
        pointer=0x11f5d+index*2 if index<29 else None
        offset=0x10000+struct.unpack_from('<H',rom,pointer)[0] if pointer is not None else {29:0x1d48a,30:0xe7d8a,31:0x1b75da,32:0x1b7620}[index]
        if pointer is not None and not 0x1d28e<=offset<=0x1d651:raise ValueError('Table des messages incompatible.')
        decoded=decoder.decode(offset,160)
        if decoded['opaque']:raise ValueError('Message de menu non décodé.')
        jp_text='';jp_raw=''
        if jp is not None and (pointer is not None or index>=31):
            jp_offset=offset if index>=31 else 0x10000+struct.unpack_from('<H',jp,pointer)[0]
            jp_text,n=japanese_view(jp,jp_offset,kanji);jp_raw=jp[jp_offset:jp_offset+n].hex()
        entries.append(dict(id=f'M{index:03d}.message',family='menu_messages',category='menus',kind='message',
                            record_id=index,game_id=index*2 if pointer is not None else None,
                            pointer_offset=pointer,offset=offset,length=decoded['length'],
                            raw_hex=rom[offset:offset+decoded['length']].hex(),english=decoded['text'],
                            subject={29:'Aide de gestion du groupe',30:'Destinataire du don',31:'Choix Oui/Non (routine A)',32:'Choix Oui/Non (routine B)'}.get(index,'Message du moteur'),
                            japanese=jp_text,jp_raw_hex=jp_raw,jp_alignment='record_pointer' if jp_text else 'none',
                            references=decoded['refs'],controls=decoded['controls'],
                            confidence='observed' if index>=29 else 'table_structure',
                            build_support='choice_stream' if index>=31 else 'native_dictionary',active=index!=0,french='',status='todo',
                            note=('Entrée zéro monocaractère conservée pour analyse.' if index==0 else 'Message natif, pas une réplique événementielle. Largeur et déclenchement à vérifier en contexte.')))
    return entries


def combat_message_entries(rom,jp=None,kanji=None):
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
                            confidence='table_structure',build_support='far_stream' if '<F8:18>' in decoded['text'] else 'native_dictionary',active=True,french='',status='todo',
                            note='Lecteur82:C86C table85:F565, affichage84:E30D. Une ligne224px conservatrice ; contexte réel à vérifier.'))
    return entries


def extract_project(rom,jp=None,kanji=None,english_traces=(),japanese_traces=()):
    observed=trace_addresses(english_traces);jp_observed=trace_addresses(japanese_traces)
    rows=candidates(rom)
    for row in rows:
        p=row['offset']
        if p in observed:row['confidence']='observed'
        if jp is not None and (jp[p-1]==15 or thg_battle_tutorials.japanese_header_matches(jp,p)):
            try:
                text,n=japanese_view(jp,p,kanji)
                row.update(japanese=text,jp_raw_hex=jp[p:p+n].hex(),
                           jp_alignment='observed' if p in jp_observed else 'same_offset_identical_header' if p in thg_battle_tutorials.OFFSETS else 'same_offset_candidate')
            except (ValueError,IndexError,KeyError):pass
    assets=inventory_entries(rom,jp,kanji)+battle_entries(rom,jp,kanji)+ability_entries(rom,jp,kanji)+menu_entries(rom,jp,kanji)+combat_message_entries(rom,jp,kanji)+thg_graphics.entries(rom)+thg_places.entries(rom,jp)+thg_places_banners.entries(rom,jp)+thg_title.entries(rom)+thg_interface.entries(rom,jp)+thg_hud_status.entries(rom,jp)+thg_inventory_commands.entries(rom,jp)+thg_battle_announcements.entries(rom,jp,kanji)+thg_battle_banner.entries(rom,jp)+thg_audit49.sources(rom)
    return dict(format='thg-fr-dialogs-1',source_sha256=SOURCE_SHA256,
                japanese_sha256=JP_SHA256 if jp is not None else None,
                scope='Event-0F candidates plus guarded event-0E00 battle tutorials; complete text coverage remains unproven.',
                categories={key:dict(label=label,extraction='partial' if key in ('dialogues','items','equipment','key_items','bestiary','skills') or any(row['category']==key for row in rows+assets) else 'pending') for key,label in CATEGORIES.items()},
                entries=rows,assets=assets)


def refresh_project(previous,fresh):
    if previous.get('format')!=fresh['format'] or previous.get('source_sha256')!=fresh['source_sha256']:
        raise ValueError('Le projet à mettre à jour ne correspond pas à cette ROM source.')
    prior={e['id']:e for e in previous['entries']+previous.get('assets',[])}
    new_ids=set()
    for row in fresh['entries']+fresh['assets']:
        new_ids.add(row['id']);old=prior.get(row['id'])
        if not old:continue
        for field in ('french','status','note','canonical_french'):
            if field in old:row[field]=old[field]
        if old.get('french') and old.get('english')!=row['english']:
            row['status']='draft';row['note']+=' Source redécodée : relecture de cette retouche nécessaire.'
        if old.get('confidence')=='observed' and old.get('raw_hex')==row.get('raw_hex'):
            row['confidence']='observed'
        if old.get('jp_alignment')=='observed' and old.get('jp_raw_hex')==row.get('jp_raw_hex'):
            row['jp_alignment']='observed'
        if not fresh.get('japanese_sha256'):
            for field in ('japanese','jp_raw_hex','jp_alignment'):
                if field in old:row[field]=old[field]
    orphans=[e for key,e in prior.items() if key not in new_ids and e.get('french')]
    fresh['orphaned_entries']=previous.get('orphaned_entries',[])+orphans
    if not fresh.get('japanese_sha256'):fresh['japanese_sha256']=previous.get('japanese_sha256')
    return fresh


def jump(pc):
    return b'\xf8\x06'+pc_to_cpu(pc).to_bytes(3,'little')


class Allocator:
    def __init__(self,rom,reserved):
        self.rom=rom;self.cursor=0x360000;self.reserved=reserved;self.regions=[]

    def allocate(self,length):
        # Keep each stream inside a LoROM bank. Aligned addresses avoid FF bytes
        # in F8 jump parameters copied through the legacy FF-terminated buffer.
        p=(self.cursor+15)&~15
        while p+length<=len(self.rom):
            if p//0x8000!=(p+length-1)//0x8000 or p%0x8000+length>0x7f00:
                p=(p//0x8000+1)*0x8000;continue
            hit=next(((a,b) for a,b in self.reserved if p<b and p+length>a),None)
            if hit:p=(hit[1]+15)&~15;continue
            if p%0x8000 and self.rom[p-1]!=0xff:
                p+=16;continue  # Preserve the first FF after existing non-FF data.
            if self.rom[p:p+length]==b'\xff'*length:
                self.cursor=p+length;self.regions.append((p,length));return p
            p+=16
        raise ValueError('Espace libre insuffisant dans la ROM.')


class NearAllocator:
    def __init__(self,rom,bank_start,reserved=()):
        self.rom=rom;self.start=bank_start;self.cursor=bank_start;self.end=bank_start+0x8000;self.regions=[]
        self.reserved=sorted(set((a,b) for a,b in reserved if a<self.end and b>bank_start))

    def allocate(self,length):
        while self.cursor+length<=self.end:
            p=self.rom.find(b'\xff'*length,self.cursor,self.end)
            if p<0:break
            self.cursor=p
            hit=next(((a,b) for a,b in self.reserved if p<b and p+length>a),None)
            if hit:self.cursor=hit[1];continue
            if p>self.start and self.rom[p-1]!=0xff:
                self.cursor+=1;continue
            if self.rom[p:p+length]==b'\xff'*length:
                self.cursor+=length;self.regions.append((p,length));return p
            self.cursor+=1
        raise ValueError('Espace libre insuffisant dans la banque de pointeurs courts.')


class NativeTables:
    """Use the English engine's unused E4..EC dictionary banks, no new CPU code."""
    def __init__(self,rom,result):
        self.rom=rom;self.result=result;self.bank=0;self.index=0;self.cursor=0x400
        self.used_banks=set();self.cache={};self.regions=[]

    def add(self,raw,deduplicate=True):
        if len(raw)>240 or b'\xff' in raw:raise ValueError('Entrée de dictionnaire français trop longue ou contenant FF.')
        if deduplicate and raw in self.cache:return self.cache[raw]
        while self.bank<9:
            base=0x3a0000-self.bank*0x8000
            if self.index>=255 or self.cursor+len(raw)+1>0x7f00:
                self.bank+=1;self.index=0;self.cursor=0x400;continue
            pointer=base+self.index*2;body=base+self.cursor
            if self.rom[pointer:pointer+2]!=b'\xff\xff' or self.rom[body:body+len(raw)+1]!=b'\xff'*(len(raw)+1):
                raise ValueError('Banque de dictionnaire français déjà occupée.')
            self.result[pointer:pointer+2]=(0x8000+self.cursor).to_bytes(2,'little')
            self.result[body:body+len(raw)+1]=raw+b'\xff'
            ref=bytes((0xe4+self.bank,self.index))
            value=(ref,body);self.cache[raw]=value;self.used_banks.add(base)
            self.regions.extend([(pointer,2),(body,len(raw)+1)])
            self.index+=1;self.cursor+=len(raw)+1
            return value
        raise ValueError('Banques de dictionnaire français pleines.')


def encoded_widths(raw,rom,font):
    from thg_codec import COMMAND_LENGTH
    widths=[0];i=0
    while i<len(raw):
        v=raw[i];i+=1
        if v==0:widths.append(0);continue
        if v==0xf8:
            sub=raw[i]
            # 0C/0E/14 copy player names (five glyphs); 10/12 can name a
            # battle unit, 16/18 an item/ability (18 reads ID at WRAM 18DF then joins
            # the same native lookup at 84:E6E0). Never count names as zero.
            widths[-1]+={0x0c:48,0x0e:48,0x14:48,0x10:80,0x12:80,0x16:100,0x18:100}.get(sub,0)
            if sub==0x04:
                # Native84:E565 dispatches widths: modes0/1 read8bits,
                # mode2 reads16bits, mode3 reads24bits, then decimal BCD.
                mode=raw[i+1]
                digits={0:3,1:3,2:5,3:8}.get(mode)
                if digits is None:raise ValueError('Mode numérique natif inconnu.')
                widths[-1]+=digits*max(glyph_width(rom,g,font) for g in range(1,11))
            i+=1+COMMAND_LENGTH[sub];continue
        if v==0xfc:i+=1;widths[-1]+=12;continue
        widths[-1]+=glyph_width(rom,v,font)
    return widths


def validate_asset(row,rom,font):
    if row.get('family')=='audit49':return thg_audit49.validate(row,rom,font,encoded_widths)
    if row.get('family')=='audit55':return thg_audit55.validate(row,rom,font,encoded_widths)
    if row.get('family')=='audit56':return thg_audit56.validate(row,rom,font,encoded_widths)
    if row.get('family')=='place_banners':return thg_places_banners.validate_text(row['id'],row['french'])
    if row.get('family')=='battle_banner':return thg_battle_banner.validate_text(row['id'],row['french'])
    if row.get('family')=='battle_announcements':return thg_battle_announcements.validate(row,rom,font,encoded_widths)
    if row.get("family")=="inventory_commands":return thg_inventory_commands.validate_text(row["id"],row["french"])
    if row.get("family")=="interface_graphics":return thg_interface.validate_text(row["id"],row["french"])
    if row.get("family")=="hud_status":return thg_hud_status.validate_text(row["id"],row["french"])
    if row.get("family")=="title_graphics":return thg_title.validate_text(row["id"],row["french"],rom)
    if row.get("family")=="place_labels":return thg_places.validate_text(row["id"],row["french"])
    if row.get("family")=="menu_graphics":return thg_graphics.validate_text(row["id"],row["french"])
    if not row.get('active',True):raise ValueError(f"{row['id']} : champ inutilisé, ne pas traduire ce pointeur de remplissage.")
    restored_b069=(row.get('id')=='B069.name' and row.get('raw_hex')=='1b4b163731ff'
                   and row.get('offset')==1467109 and rom[1467109:1467115]==bytes.fromhex('1b4b163731ff')
                   and special_tokens(row['french'])==['<F8:0C00>'])
    if special_tokens(row['english'])!=special_tokens(row['french']) and not restored_b069:
        raise ValueError(f"{row['id']} : conserver icônes, commandes et variables dans le même ordre.")
    if any(t.startswith(('<F8:06','<F8:08')) for t in special_tokens(row['english'])):
        raise ValueError(f"{row['id']} : redirection préexistante à analyser.")
    raw=encode(row['french'])
    if any(v in (254,255) for v in raw):raise ValueError('Terminateur interdit dans une retouche.')
    if row.get('build_support')=='choice_stream':
        parts=raw.split(b'\xf8\x00')
        if len(parts)!=2 or any(b'\x00' in part for part in parts):
            raise ValueError(f"{row['id']} : conserver deux choix sur une ligne chacun.")
        widths=[encoded_widths(part,rom,font)[0] for part in parts]
        if max(widths)>48:raise ValueError(f"{row['id']} : choix trop large (maximum 48 pixels).")
        if len(raw)>240:raise ValueError('Choix trop long pour le tampon.')
        return raw,widths
    widths=encoded_widths(raw,rom,font)
    if len(widths)!=1:raise ValueError(f"{row['id']} : champ de menu sur une seule ligne.")
    # Inventory names occupy a 96-pixel bitmap slice. A 100-pixel label was
    # visibly clipped in the native scrolling menu; skill names have more room.
    maximum=80 if row['family']=='battle_units' else (96 if row['family']=='inventory' else 100) if row['kind']=='name' else 224
    if widths[0]>maximum:raise ValueError(f"{row['id']} : {widths[0]} pixels, maximum conservateur {maximum}.")
    if row['family']=='battle_units' and len(raw)>10:
        raise ValueError(f"{row['id']} : {len(raw)} octets, le moteur ne copie que les dix premiers.")
    if len(raw)>240:raise ValueError(f"{row['id']} : plus de 240 octets dans le tampon de texte.")
    return raw,widths


def wrap_dialogue(text,rom,font,line_width=None):
    """Reflow words to the native frame width; keep punctuation with its word.

    The caller must still validate against the source frame's line count.
    This never changes the frame, command sequence or words themselves.
    """
    if re.search(r'<(?:FC|BYTE):',text):
        raise ValueError('Largeur inconnue pour certains marqueurs ; répartir ces lignes manuellement.')
    words=[]
    for word in text.split():
        if words and re.fullmatch(r'[!?;:]+',word):words[-1]+=' '+word
        else:words.append(word)
    lines=[];line=''
    for word in words:
        attempt=(line+' '+word).strip()
        maximum=line_width or (216 if not lines else 224)
        if line and encoded_widths(encode(attempt),rom,font)[0]>maximum:
            lines.append(line);line=word
        else:line=attempt
        if encoded_widths(encode(line),rom,font)[0]>(line_width or (216 if not lines else 224)):
            raise ValueError('Un mot ou marqueur dépasse la largeur du cadre ; raccourcir le texte.')
    if line:lines.append(line)
    return '\n'.join(lines)


def token_chunks(raw,maximum=224):
    """Split only between glyphs/commands; reset the engine's 8-bit Y index."""
    from thg_codec import COMMAND_LENGTH
    tokens=[];i=0
    while i<len(raw):
        n=2+COMMAND_LENGTH[raw[i+1]] if raw[i]==248 else 2 if raw[i]==252 else 1
        tokens.append(raw[i:i+n]);i+=n
    chunks=[];current=bytearray()
    for token in tokens:
        if len(current)+len(token)>maximum:
            chunks.append(bytes(current));current.clear()
        current.extend(token)
    chunks.append(bytes(current))
    return chunks


# JP uses player-name copies in these exact curated streams.
# EN replaced them with literal names. Signature and ordered commands are fixed.
RESTORED_PLAYER_NAMES = {
    'D18FCEB': ('1a112c38111b4b1637314711fdd5112e2c3737113830113f33300023302f111e2c39481142333a113d3037343fee9aff', ('<F8:0C00>',)),
    'D18FDED': ('20393744113a3930113a3111403e11382c4411fb5e113a391133343e00ee9d11ff', ('<F8:0C00>',)),
    'D0FF708': ('1a4641301138303f11fd00111b4bf0d8ff', ('<F8:0C00>',)),
    'D0FF8B5': ('253a111b4b163731114b111a1133303d302d4411faf900443a40113f3a112c112f4030370c111f3a3a39113f3af0e1ff', ('<F8:0C00>',)),
    'D0FF906': ('1940330b111b4b1637310b1128333a463e11fd000b112a3a4046413000323a3ff0e3ff', ('<F8:0C00>',)),
    'D190EA2': ('283011fd0b113f3a11fd3011232c3439112c392f11213a39322c471111ff', ('<F8:0C02>', '<F8:0C03>')),
}


def validate_translation(row,rom,font):
    source_tokens=special_tokens(row['english'])
    if row['id'] in RESTORED_PLAYER_NAMES:
        signature,restored_tokens=RESTORED_PLAYER_NAMES[row['id']]
        at=int(row['id'][1:],16);raw_source=bytes.fromhex(signature)
        if row.get('offset')!=at or row.get('raw_hex')!=signature or rom[at:at+len(raw_source)]!=raw_source:
            raise ValueError('Signature source du nom rétabli incompatible.')
        source_tokens=list(restored_tokens)
    actual_tokens=special_tokens(row['french'])
    if source_tokens!=actual_tokens:
        raise ValueError(f"{row['id']} : conserver les commandes et variables dans le même ordre.")
    # Relocating text with an existing flow-changing command needs separate analysis.
    if any(t.startswith(('<F8:06','<F8:08')) for t in source_tokens):
        raise ValueError(f"{row['id']} : redirection préexistante à analyser manuellement.")
    raw=encode(row['french'])
    if b'\xff' in raw or b'\xfe' in raw:raise ValueError('Terminateur interdit dans le texte traduit.')
    widths=[]
    for line in row['french'].split('\n'):
        if '<' in line and re.search(r'<(?:FC|BYTE):',line):
            widths.append(None);continue
        widths.append(encoded_widths(encode(line),rom,font)[0])
    for i,width in enumerate(widths):
        maximum=216 if i==0 or row['id'] in thg_battle_tutorials.IDS else 224
        if width is not None and width>maximum:
            raise ValueError(f"{row['id']} : ligne {i+1}, {width} pixels pour un maximum de {maximum} ; ajouter un retour à la ligne.")
    line_limit=2 if row['id'] in thg_battle_tutorials.IDS else min(4,len(row['english'].split('\n')))
    if len(widths)>line_limit:
        raise ValueError(f"{row['id']} : {len(widths)} lignes pour un cadre limité à {line_limit} lignes. Redimensionnement du cadre à analyser.")
    return raw,widths


SCREEN_LINE_CHARS=set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz .,'àèéù")
CREDITS_LINE_MAX=32
INTRO_LINE_MAX=30


def validate_screen_line(row):
    """Crédits de fin (tilemap idx4) et intro (idx3) : une cellule centrée par rang.

    Police de tuiles figée : accents limités à à è é ù (apostrophe fabriquée au
    build), ponctuation limitée à . et ,. Les guillemets des rangs 0 et 3 des
    crédits sont ajoutés par credits_build.py et ne figurent pas dans le texte.
    """
    text=row['french']
    maximum=CREDITS_LINE_MAX if row.get('family')=='credits' else INTRO_LINE_MAX
    label=('Crédit de fin rang ' if row.get('family')=='credits' else 'Intro rang ')+row['id'].split('.',1)[1]
    if len(text)>maximum:
        raise ValueError(f"{label} : {len(text)} caractères pour un maximum de {maximum} par ligne ; raccourcir la ligne.")
    bad=[c for c in dict.fromkeys(text) if c not in SCREEN_LINE_CHARS]
    if bad:
        raise ValueError(f"{label} : caractère(s) interdit(s) {' '.join('«'+c+'»' for c in bad)} ; seuls A-Z, a-z, espace, point, virgule, apostrophe, à, è, é, ù sont disponibles.")
    return len(text)


def make_ips(before,after):
    """Build an IPS patch, including ROM expansion or truncation.

    IPS records address the headerless ROM image. When the target is larger,
    every byte in the added tail is emitted (including zero bytes), so applying
    the patch expands the image to the exact target length.
    """
    before=bytes(before);after=bytes(after)
    if len(after)>0x1000000:
        raise ValueError('IPS ne peut pas adresser une ROM de plus de 16 Mio.')
    result=bytearray(b'PATCH')

    def record(start,payload):
        if start==0x454f46:
            raise ValueError('Offset réservé par IPS.')
        if start<0 or start>0xffffff or not payload or len(payload)>0xffff:
            raise ValueError('Enregistrement IPS hors limites.')
        result.extend(start.to_bytes(3,'big'))
        result.extend(len(payload).to_bytes(2,'big'))
        result.extend(payload)

    common=min(len(before),len(after));i=0
    while i<common:
        if before[i]==after[i]:
            i+=1;continue
        start=i
        while i<common and before[i]!=after[i] and i-start<0xffff:
            i+=1
        record(start,after[start:i])

    # IPS has no explicit "expand" field: writing the complete new tail makes
    # standard patchers extend the output, even when some bytes are 0x00.
    if len(after)>len(before):
        start=len(before)
        while start<len(after):
            end=min(start+0xffff,len(after))
            record(start,after[start:end])
            start=end

    result.extend(b'EOF')
    if len(after)<len(before):
        result.extend(len(after).to_bytes(3,'big'))
    return bytes(result)


def apply_ips(before,patch):
    """Apply the IPS subset used by this project, including size changes."""
    before=bytes(before);patch=bytes(patch)
    if not patch.startswith(b'PATCH'):
        raise ValueError('En-tête IPS invalide.')
    result=bytearray(before);i=5
    while True:
        if i+3>len(patch):
            raise ValueError('Patch IPS tronqué avant EOF.')
        if patch[i:i+3]==b'EOF':
            i+=3
            break
        if i+5>len(patch):
            raise ValueError('En-tête d’enregistrement IPS tronqué.')
        offset=int.from_bytes(patch[i:i+3],'big')
        length=int.from_bytes(patch[i+3:i+5],'big');i+=5
        if length:
            if i+length>len(patch):
                raise ValueError('Données d’enregistrement IPS tronquées.')
            payload=patch[i:i+length];i+=length
        else:
            if i+3>len(patch):
                raise ValueError('Enregistrement RLE IPS tronqué.')
            count=int.from_bytes(patch[i:i+2],'big');value=patch[i+2];i+=3
            if count==0:
                raise ValueError('Enregistrement RLE IPS vide.')
            payload=bytes((value,))*count
        end=offset+len(payload)
        if end>0x1000000:
            raise ValueError('Enregistrement IPS au-delà de 16 Mio.')
        if end>len(result):
            result.extend(b'\x00'*(end-len(result)))
        result[offset:end]=payload
    remaining=patch[i:]
    if remaining:
        if len(remaining)!=3:
            raise ValueError('Taille de troncature IPS invalide.')
        size=int.from_bytes(remaining,'big')
        if size>0x1000000:
            raise ValueError('Taille finale IPS au-delà de 16 Mio.')
        del result[size:]
    return bytes(result)


def build_project(rom,project):
    # Identité de la base vérifiée avant tout patch (SHA256 + CRC32 + checksum en-tête) :
    # seule la base US est compatible avec les tables de texte traduites.
    base=thg_bases.identify(rom)
    if base is None:
        raise ValueError(thg_bases.refusal(None))
    if base['key']!='us':
        raise ValueError(thg_bases.refusal(base))
    if project.get('format')!='thg-fr-dialogs-1' or project.get('source_sha256')!=SOURCE_SHA256:
        raise ValueError('Projet ou ROM source incompatible.')
    if any(e.get('french') for e in project.get('orphaned_entries',[])):
        raise ValueError('Des retouches orphelines restent à réconcilier dans orphaned_entries ; aucune ne doit être perdue silencieusement.')
    canonical={e['id']:e for e in candidates(rom)}
    rows=project['entries']
    if len(rows)!=len(canonical) or {e['id'] for e in rows}!=set(canonical):
        raise ValueError('Identifiants du catalogue incomplets ou dupliqués.')
    selected=[]
    for row in rows:
        ref=canonical[row['id']]
        for field in ('offset','length','raw_hex','english','references','controls'):
            if row.get(field)!=ref[field]:raise ValueError(f"{row['id']} : métadonnée source modifiée ({field}).")
        if row.get('french'):selected.append(row)
    asset_source=inventory_entries(rom)+battle_entries(rom)+ability_entries(rom)+menu_entries(rom)+combat_message_entries(rom)+thg_graphics.entries(rom)+thg_places.entries(rom)+thg_places_banners.entries(rom)+thg_title.entries(rom)+thg_interface.entries(rom)+thg_hud_status.entries(rom)+thg_inventory_commands.entries(rom)+thg_battle_announcements.entries(rom)+thg_battle_banner.entries(rom)
    if any(x.get('family')=='audit49' for x in project.get('assets',[])):
        asset_source+=thg_audit49.sources(rom)
    if any(x.get('family')=='audit55' for x in project.get('assets',[])):
        asset_source+=thg_audit55.sources(rom)
    if any(x.get('family')=='audit56' for x in project.get('assets',[])):
        asset_source+=thg_audit56.sources(rom)
    asset_canonical={e['id']:e for e in asset_source};asset_rows=project.get('assets',[])
    if len(asset_rows)!=len(asset_canonical) or {e['id'] for e in asset_rows}!=set(asset_canonical):
        raise ValueError('Catalogue inventaire / bestiaire / compétences / menus / lieux incomplet ou dupliqué. Mettre à jour le projet avec conservation des retouches.')
    selected_assets=[]
    for row in asset_rows:
        ref=asset_canonical[row['id']]
        for field in ('family','category','kind','record_id','game_id','pointer_offset','offset','length','raw_hex','english','references','controls','active','build_support'):
            if row.get(field)!=ref[field]:raise ValueError(f"{row['id']} : métadonnée source modifiée ({field}).")
        # Numeric puzzle answers are already language-neutral. Preserve their bytes,
        # without creating an unnecessary jump or changing the selector indices.
        if row.get('french') and not thg_audit49.numeric_passthrough(row):
            selected_assets.append(row)
    if not selected and not selected_assets:
        return rom,dict(translated=0,dialog_translated=0,inventory_translated=0,bestiary_translated=0,ability_translated=0,menu_translated=0,graphics_translated=0,title_translated=0,places_translated=0,combat_message_translated=0,allocations=[],warnings=[])
    selected.sort(key=lambda e:e['offset'])
    for a,b in zip(selected,selected[1:]):
        if a['offset']+a['length']>b['offset']:raise ValueError(f"Candidats imbriqués : {a['id']}, {b['id']}.")
    result=bytearray(rom);font=french_font(rom);changes=[];warnings=[];protected_writes=[]
    native=NativeTables(rom,result)
    source_spans=[(e['offset'],e['offset']+e['length']) for e in asset_source]+[(thg_places.FONT_RESOURCE,thg_places.FONT_RESOURCE+634)]+[(thg_interface.CONFIG_SOURCE,thg_interface.CUSTOM_END)]
    near_items=NearAllocator(rom,0xe0000,source_spans);near_battle=NearAllocator(rom,0x160000,source_spans)
    near_menu=NearAllocator(rom,0x18000,source_spans)
    near_title=NearAllocator(rom,0x28000,source_spans+[(e['offset'],e['offset']+e['length']) for e in rows])
    announcements=[row for row in selected_assets if row.get('family')=='battle_announcements']
    near_announcements=NearAllocator(rom,0x20000,source_spans+[(e['offset'],e['offset']+e['length']) for e in rows])
    near_announcements.cursor=thg_battle_announcements.TEXT_REGION[0];near_announcements.end=thg_battle_announcements.TEXT_REGION[1]
    announcement_details=None
    inventory_commands=[row for row in selected_assets if row.get('family')=='inventory_commands']
    inventory_spans=source_spans+[(e['offset'],e['offset']+e['length']) for e in rows]+[(thg_inventory_commands.TABLE,thg_inventory_commands.SOURCE_END)]
    near_inventory=NearAllocator(rom,0x10000,inventory_spans)
    near_inventory_font=NearAllocator(rom,thg_inventory_commands.FONT_BANK,inventory_spans)
    inventory_details=None
    compiled_assets={e['id']:validate_asset(e,rom,font) for e in selected_assets}
    groups=defaultdict(list)
    for row in asset_source:
        if row['family'] in ('inventory','abilities','menu_messages'):groups[row['offset']].append(row)
    spans=sorted((p,p+group[0]['length']) for p,group in groups.items())
    overlapping=set()
    for i,(start,end) in enumerate(spans):
        for other,other_end in spans[i+1:]:
            if other>=end:break
            overlapping.update((start,other))
    selected_by_id={e['id']:e for e in selected_assets}
    original_stubs={};private_stubs={}
    for row in selected_assets:
        if row.get('build_support') in ('event_inline','battle_table','choice_stream','far_stream','compressed_tilemap','compressed_places','compressed_title','compressed_interface','bitmap_hud','inventory_command_graphics','direct_announcement','compressed_battle_banner') or row.get('family')=='place_banners':continue
        raw,widths=compiled_assets[row['id']]
        if row['family']=='battle_units':
            body=near_battle.allocate(len(raw)+1)
            result[body:body+len(raw)+1]=raw+b'\xff'
            result[row['pointer_offset']:row['pointer_offset']+2]=(pc_to_cpu(body)&0xffff).to_bytes(2,'little')
            protected_writes.extend([(body,len(raw)+1),(row['pointer_offset'],2)])
            changes.append(dict(id=row['id'],family=row['family'],pointer_offset=row['pointer_offset'],body=body,widths=widths))
        else:
            ref,body=native.add(raw)
            group=groups[row['offset']]
            same_all=all(e['id'] in selected_by_id and compiled_assets[e['id']][0]==raw for e in group)
            inplace=same_all and row['offset'] not in overlapping and row['length']>=3
            if inplace:
                stub=row['offset']
                if stub not in original_stubs:
                    result[stub:stub+3]=ref+b'\xff';original_stubs[stub]=raw
                    protected_writes.append((stub,3))
            else:
                key=(row['offset'],raw)
                if key not in private_stubs:
                    near=near_menu if row['family']=='menu_messages' else near_items
                    stub=near.allocate(3);result[stub:stub+3]=ref+b'\xff';private_stubs[key]=stub
                    protected_writes.append((stub,3))
                stub=private_stubs[key]
                if row['pointer_offset'] is None:raise ValueError(f"{row['id']} : source sans pointeur relocalisable, analyse nécessaire.")
                result[row['pointer_offset']:row['pointer_offset']+2]=(pc_to_cpu(stub)&0xffff).to_bytes(2,'little')
                protected_writes.append((row['pointer_offset'],2))
            changes.append(dict(id=row['id'],family=row['family'],stub=stub,body=body,
                                shared_source=len(group),private_pointer=not inplace,widths=widths))
        if row.get('status')!='reviewed':warnings.append(f"{row['id']} : traduction non marquée relue.")
    stream_rows=selected+[e for e in selected_assets if e.get('build_support') in ('choice_stream','far_stream')]
    short={}
    for row in stream_rows:
        if 3<=row['length']<6:
            short[row['id']]=native.add(b'\x00'*5,deduplicate=False)
    allocator=Allocator(rom,[(p,p+0x8000) for p in native.used_banks]+([(thg_inventory_commands.FONT_BANK,thg_inventory_commands.FONT_BANK+0x8000)] if inventory_commands or announcements else []))
    for row in stream_rows:
        if any(row['offset']<start+length and row['offset']+row['length']>start for start,length in protected_writes):
            raise ValueError(f"{row['id']} : la zone source chevauche une retouche de menu ; réexaminer cette racine candidate.")
        raw,widths=compiled_assets[row['id']] if row.get('build_support') in ('choice_stream','far_stream') else validate_translation(row,rom,font)
        if row['length']<3:
            if len(raw)+1!=row['length']:raise ValueError(f"{row['id']} : réplique trop courte pour une redirection.")
            result[row['offset']:row['offset']+len(raw)]=raw
            protected_writes.append((row['offset'],len(raw)))
            changes.append(dict(id=row['id'],inline=True,widths=widths));continue
        segments=token_chunks(raw)
        positions=[allocator.allocate(len(segment)+5) for segment in segments]
        end=row['offset']+row['length']-1
        for i,(segment,p) in enumerate(zip(segments,positions)):
            following=positions[i+1] if i+1<len(positions) else end
            result[p:p+len(segment)+5]=segment+jump(following)
        root=row['offset']
        if row['length']>=6:
            prefix=jump(positions[0])
        else:
            ref,trampoline=short[row['id']]
            result[trampoline:trampoline+6]=jump(positions[0])+b'\xff'
            prefix=ref
        # The event scanner also reads the original inline slot up to FE or FF. Fill
        # its remainder with safe single-byte spaces so a cut dictionary operand
        # cannot accidentally consume its terminator. The renderer jumps over this pad.
        assert rom[end] in (0xfe,0xff)
        result[root:end]=prefix+b'\x11'*(end-root-len(prefix))
        protected_writes.append((root,end-root))
        if row.get('confidence')!='observed':warnings.append(f"{row['id']} : racine non observée en émulateur.")
        if row.get('status')!='reviewed':warnings.append(f"{row['id']} : traduction non marquée relue.")
        changes.append(dict(id=row['id'],root=root,segments=positions,length=len(raw),widths=widths))
    for row in selected_assets:
        if row['build_support']!='event_inline':
            continue
        start=row['offset']
        capacity=row['length']-1
        if any(start<p+n and start+capacity>p for p,n in protected_writes):
            raise ValueError('Chevauchement de fenêtre événementielle '+row['id'])
        raw,widths=compiled_assets[row['id']]
        result[start:start+capacity]=raw.ljust(capacity,b'\x11')
        protected_writes.append((start,capacity))
        changes.append(dict(id=row['id'],root=start,inline=True,widths=widths))
        warnings.append(row['id']+' : vérifier le rendu de la retouche dans Mesen.')
    graphics=[row for row in selected_assets if row.get('family')=='menu_graphics']
    if graphics:
        packed,used_size=thg_graphics.build(rom,graphics)
        start=thg_graphics.RESOURCE;length=thg_graphics.COMPRESSED_SIZE
        if any(start<p+n and start+length>p for p,n in protected_writes):
            raise ValueError('Chevauchement de la ressource graphique de sauvegarde.')
        result[start:start+length]=packed;protected_writes.append((start,length))
        for row in graphics:
            changes.append(dict(id=row['id'],family=row['family'],resource=start,compressed_bytes=used_size,widths=compiled_assets[row['id']][1]))
            if row.get('status')!='reviewed':warnings.append(f"{row['id']} : traduction non marquée relue.")
    interface=[row for row in selected_assets if row.get('family')=='interface_graphics']
    hud=[row for row in selected_assets if row.get('family')=='hud_status']
    if interface or hud or inventory_commands or project.get('bottom_bar_pv'):
        for stream_builder,operands in ((thg_interface.config_stream,thg_interface.CONFIG_OPERANDS),(thg_interface.custom_stream,thg_interface.CUSTOM_OPERANDS)):
            stream=stream_builder(rom,interface)
            if stream is None:continue
            body=near_menu.allocate(len(stream))
            result[body:body+len(stream)]=stream
            pointer=pc_to_cpu(body)&0xFFFF
            for operand,value in zip(operands,(pointer&255,pointer>>8)):
                if any(p<=operand<p+n for p,n in protected_writes):
                    raise ValueError('Chevauchement du pointeur des réglages.')
                result[operand]=value;protected_writes.append((operand,1))
            protected_writes.append((body,len(stream)))
        resources=thg_interface.build(rom,interface,hud,bottom_bar_pv=bool(project.get('bottom_bar_pv')))
        if inventory_commands:
            resources,inventory_writes,inventory_details=thg_inventory_commands.build(rom,inventory_commands,resources,near_inventory_font,near_inventory)
            for start,data,label in inventory_writes:
                if any(start<p+n and start+len(data)>p for p,n in protected_writes):
                    raise ValueError('Chevauchement des commandes graphiques d’inventaire : '+label)
                result[start:start+len(data)]=data;protected_writes.append((start,len(data)))
            for row in inventory_commands:
                changes.append(dict(id=row['id'],family=row['family'],widths=compiled_assets[row['id']][1]))
                if row.get('status')!='reviewed':warnings.append(f"{row['id']} : traduction non marquée relue.")
        for start,packed in resources:
            length=len(packed)
            clash=next(((p,n) for p,n in protected_writes if start<p+n and start+length>p),None)
            if clash is not None:
                raise ValueError(f'Chevauchement de la ressource graphique d’interface : {start:06X}+{length} avec {clash[0]:06X}+{clash[1]}.')
            result[start:start+length]=packed;protected_writes.append((start,length))
        for row in interface+hud:
            changes.append(dict(id=row['id'],family=row['family'],resources=[dict(offset=start,compressed_bytes=len(packed)) for start,packed in resources],widths=compiled_assets[row['id']][1]))
            if row.get('status')!='reviewed':warnings.append(f"{row['id']} : traduction non marquée relue.")
    if announcements:
        writes,announcement_details=thg_battle_announcements.build(rom,announcements,font,encoded_widths,near_announcements,near_inventory_font)
        for start,data,label in writes:
            if any(start<p+n and start+len(data)>p for p,n in protected_writes):
                raise ValueError('Chevauchement des annonces de combat : '+label)
            result[start:start+len(data)]=data;protected_writes.append((start,len(data)))
        for row in announcements:
            changes.append(dict(id=row['id'],family=row['family'],widths=compiled_assets[row['id']][1]))
            if row.get('status')!='reviewed':warnings.append(f"{row['id']} : traduction non marquée relue.")
    objectives=[row for row in selected_assets if row.get('build_support')=='battle_table']
    for start,data,key in thg_audit49.battle_writes(rom,objectives,compiled_assets,near_announcements):
        if any(start<p+n and start+len(data)>p for p,n in protected_writes):
            raise ValueError('Chevauchement de consigne '+key)
        result[start:start+len(data)]=data
        protected_writes.append((start,len(data)))
        changes.append(dict(id=key,offset=start,length=len(data),widths=compiled_assets[key][1]))
    for row in objectives:
        warnings.append(row['id']+' : vérifier le rendu de la retouche en combat.')
    banner_details=None
    banners=[row for row in selected_assets if row.get('family')=='battle_banner']
    if banners:
        writes,banner_details=thg_battle_banner.build(rom,banners[0]['french'])
        for start,data in writes:
            if any(start<p+n and start+len(data)>p for p,n in protected_writes):
                raise ValueError('Chevauchement du bandeau de combat.')
            result[start:start+len(data)]=data;protected_writes.append((start,len(data)))
        changes.append(dict(id=banners[0]['id'],family='battle_banner',details=banner_details))
        if banners[0].get('status')!='reviewed':warnings.append(f"{banners[0]['id']} : traduction non marquée relue.")
    titles=[row for row in selected_assets if row.get('family')=='title_graphics']
    if titles:
        descriptor_body=None
        if thg_title.needs_extension(rom,titles):
            descriptor=thg_title.extended_descriptor(rom);descriptor_body=near_title.allocate(len(descriptor))
            result[descriptor_body:descriptor_body+len(descriptor)]=descriptor
            for operand in (thg_title.POINTER_LOW,thg_title.POINTER_HIGH):
                if any(p<=operand<p+n for p,n in protected_writes):
                    raise ValueError('Chevauchement du pointeur des sprites du titre.')
            pointer=pc_to_cpu(descriptor_body)&0xffff
            result[thg_title.POINTER_LOW]=pointer&255;result[thg_title.POINTER_HIGH]=pointer>>8
            protected_writes.extend([(descriptor_body,len(descriptor)),(thg_title.POINTER_LOW,1),(thg_title.POINTER_HIGH,1)])
        packed,used_size=thg_title.build(rom,titles)
        start=thg_title.RESOURCE;length=thg_title.COMPRESSED_SIZE
        if any(start<p+n and start+length>p for p,n in protected_writes):
            raise ValueError('Chevauchement de la ressource graphique du titre.')
        result[start:start+length]=packed;protected_writes.append((start,length))
        for row in titles:
            changes.append(dict(id=row['id'],family=row['family'],resource=start,compressed_bytes=used_size,descriptor=descriptor_body,widths=compiled_assets[row['id']][1]))
            if row.get('status')!='reviewed':warnings.append(f"{row['id']} : traduction non marquée relue.")
    places=[row for row in selected_assets if row.get('family')=='place_labels']
    if places:
        font_packed=thg_places.build_font(rom);font_body=near_battle.allocate(len(font_packed))
        result[font_body:font_body+len(font_packed)]=font_packed
        struct.pack_into('<H',result,thg_places.FONT_POINTER,pc_to_cpu(font_body)&0xffff)
        protected_writes.extend([(font_body,len(font_packed)),(thg_places.FONT_POINTER,2)])
        packed=thg_places.build(rom,places);body=near_battle.allocate(len(packed))
        result[body:body+len(packed)]=packed
        struct.pack_into('<H',result,thg_places.POINTER,pc_to_cpu(body)&0xffff)
        protected_writes.extend([(body,len(packed)),(thg_places.POINTER,2)])
        for row in places:
            changes.append(dict(id=row['id'],family=row['family'],resource=body,compressed_bytes=len(packed),font_resource=font_body,font_compressed_bytes=len(font_packed),widths=compiled_assets[row['id']][1]))
            if row.get('status')!='reviewed':warnings.append(f"{row['id']} : traduction non marquée relue.")
    banners=[row for row in selected_assets if row.get('family')=='place_banners']
    pool_details=None
    if banners and project.get('place_banners_active'):
        pool=thg_places_banners.build(rom,[row for row in asset_rows if row.get('family')=='place_banners'])
        start=thg_places_banners.BLOCK;length=thg_places_banners.CAPACITY
        if any(start<p+n and start+length>p for p,n in protected_writes):
            raise ValueError('Chevauchement du pool de bannières de lieux.')
        result[start:start+length]=pool
        protected_writes.append((start,length))
        pool_details=dict(resource=start,capacity=length,pool_bytes=len(pool),translated=len(banners))
        for row in banners:
            changes.append(dict(id=row['id'],family=row['family'],resource=start,widths=compiled_assets[row['id']][1]))
            if row.get('status')!='reviewed':warnings.append(f"{row['id']} : traduction non marquée relue.")
    elif banners:
        warnings.append('place_banners_active faux : traductions de bannières ignorées, ROM de référence inchangée (consommateur jamais observé en émulation).')
    used={v for row in selected+selected_assets if row.get('family') not in ('menu_graphics','place_labels','place_banners','title_graphics','interface_graphics','hud_status','inventory_commands','battle_banner') for v in encode(row['french']) if v in font}
    for code in used:
        start=FONT+(code-1)*22;result[start:start+22]=font[code]
        protected_writes.append((start,22))
    # At 4 MiB the checksum is the sum of all ROM bytes. Its four bytes sum to 510.
    result[0x7fdc:0x7fe0]=b'\xff\xff\x00\x00'
    checksum=sum(result)&0xffff
    struct.pack_into('<HH',result,0x7fdc,checksum^0xffff,checksum)
    protected_writes.extend(allocator.regions+native.regions+[(0x7fdc,4)])
    # Patches cinéma (intro idx3 + police idx0, crédits idx4) après la somme de contrôle,
    # comme la fusion manuelle validée (merge_patch_alpha33.py) : les zones cinéma ne
    # participent pas à la somme de contrôle de la ROM texte, fidèlement reproduite ici.
    cinema=thg_cine.apply_cinema(rom,result,project)
    if cinema:
        for start,length in cinema['writes']:
            if any(start<p+n and start+length>p for p,n in protected_writes):
                raise ValueError(f'Chevauchement du patch cinéma : {start:06X}+{length} avec une écriture texte.')
            protected_writes.append((start,length))
    counts=Counter(e['family'] for e in selected_assets);category_counts=Counter(e['category'] for e in selected_assets)
    return bytes(result),dict(translated=len(selected)+len(selected_assets),dialog_translated=len(selected),
                             battle_objectives_translated=len(objectives),event_choices_translated=category_counts['event_choices'],inventory_translated=counts['inventory'],bestiary_translated=counts['battle_units'],ability_translated=counts['abilities'],menu_translated=category_counts['menus'],combat_message_translated=category_counts['combat_messages'],graphics_translated=counts['menu_graphics']+counts['title_graphics']+counts['interface_graphics']+counts['inventory_commands']+counts['battle_banner'],inventory_commands_translated=counts['inventory_commands'],interface_translated=counts['interface_graphics'],title_translated=counts['title_graphics'],places_translated=counts['place_labels'],hud_translated=counts['hud_status'],
                             allocations=allocator.regions,near_item_allocations=near_items.regions,
                             near_battle_allocations=near_battle.regions,near_menu_allocations=near_menu.regions,native_table_banks=sorted(native.used_banks),
                             allowed_write_spans=protected_writes,
                             battle_banner_details=banner_details,battle_announcement_details=announcement_details,near_announcement_allocations=near_announcements.regions,inventory_command_details=inventory_details,near_inventory_allocations=near_inventory.regions,inventory_font_allocations=near_inventory_font.regions,
                             place_banners_translated=counts['place_banners'],place_banners_pool=pool_details,
                             changes=changes,font_codes=sorted(used),warnings=warnings,
                             bottom_bar_pv=bool(project.get('bottom_bar_pv')),
                             cinema=cinema,
                             checksum=f'{checksum:04X}',sha256=hashlib.sha256(result).hexdigest(),
                             emulator_validation='not automatically certified by builder')


def main():
    parser=argparse.ArgumentParser(description=__doc__,epilog="La compilation française utilise obligatoirement la base US exacte. La ROM JP exacte peut être fournie séparément avec --japanese-base pour produire un IPS JP → FR ; elle ne sert pas de base au moteur de traduction.")
    sub=parser.add_subparsers(dest='command',required=True)
    ex=sub.add_parser('extract');ex.add_argument('english');ex.add_argument('project');ex.add_argument('--japanese');ex.add_argument('--trace',action='append',default=[]);ex.add_argument('--jp-trace',action='append',default=[]);ex.add_argument('--refresh',action='store_true')
    bu=sub.add_parser('build',description="Compile le projet en IPS. La ROM source doit être la base US exacte (SHA256 aa330a62…, CRC32 41FF68C7, checksum en-tête 5B07, 4 Mio) : la traduction FR repose sur ses tables de texte. Toute autre base — japonaise, inconnue ou corrompue — est refusée avant tout patch, sans option de contournement.")
    bu.add_argument('english');bu.add_argument('project');bu.add_argument('ips');bu.add_argument('--rom-output');bu.add_argument('--japanese-base',help='ROM japonaise originale validée, utilisée pour produire un IPS japonais → français');bu.add_argument('--japanese-ips-output',help='Fichier IPS à appliquer à la ROM japonaise');bu.add_argument('--japanese-rom-output',help='ROM française complète générée depuis la base japonaise')
    args=parser.parse_args()
    try:
        # Refus anticipé et éducatif : la CLI n'accepte que la base US.
        base=thg_bases.identify_path(args.english)
        if base is None or base['key']!='us':
            raise ValueError(thg_bases.refusal(base))
        header,rom=load_rom(args.english)
        if args.command=='extract':
            jp=load_rom(args.japanese,True)[1] if args.japanese else None
            chars=json.loads(Path(__file__).with_name('jp_characters.json').read_text(encoding='utf-8'))['characters']
            project=extract_project(rom,jp,chars,args.trace,args.jp_trace)
            target=Path(args.project)
            if target.resolve() in {Path(args.english).resolve(),Path(args.japanese).resolve() if args.japanese else None}:
                raise ValueError('Le projet doit être distinct des ROM sources.')
            if target.exists():
                if not args.refresh:raise ValueError('Le projet existe déjà. Utiliser --refresh pour conserver les retouches pendant la mise à jour.')
                project=refresh_project(json.loads(target.read_text(encoding='utf-8')),project)
            contents=json.dumps(project,ensure_ascii=False,indent=2)
            temporary=target.with_suffix('.json.tmp');temporary.write_text(contents,encoding='utf-8');temporary.replace(target)
            print(f"{len(project['entries'])} répliques candidates et {len(project['assets'])} champs de tables extraits.")
        else:
            project=json.loads(Path(args.project).read_text(encoding='utf-8'))
            result,report=build_project(rom,project)
            jp_header=jp_rom=None
            jp_base=None
            jp_ips_output=getattr(args,'japanese_ips_output',None)
            jp_rom_output=getattr(args,'japanese_rom_output',None)
            jp_base_path=getattr(args,'japanese_base',None)
            if (jp_ips_output or jp_rom_output) and not jp_base_path:
                raise ValueError('Indiquez --japanese-base pour produire une sortie destinée à la ROM japonaise.')
            if jp_base_path:
                if not (jp_ips_output or jp_rom_output):
                    raise ValueError('--japanese-base exige --japanese-ips-output et/ou --japanese-rom-output.')
                jp_base=thg_bases.identify_path(jp_base_path)
                if jp_base is None or jp_base['key']!='jp':
                    raise ValueError('La source japonaise doit être la ROM JP exacte et intacte.')
                jp_header,jp_rom=load_rom(jp_base_path,True)
            destinations=[Path(args.ips),Path(args.ips).with_suffix('.build.json')]
            if args.rom_output:destinations.append(Path(args.rom_output))
            if jp_ips_output:destinations.append(Path(jp_ips_output))
            if jp_rom_output:destinations.append(Path(jp_rom_output))
            protected={Path(args.english).resolve(),Path(args.project).resolve()}
            if jp_base_path:protected.add(Path(jp_base_path).resolve())
            if any(p.resolve() in protected for p in destinations) or len({p.resolve() for p in destinations})!=len(destinations):
                raise ValueError('Les sorties doivent être distinctes des sources et entre elles.')
            us_patch=make_ips(rom,result)
            if apply_ips(rom,us_patch)!=result:
                raise ValueError('Vérification interne du patch US échouée.')
            Path(args.ips).write_bytes(us_patch)
            report['us_export']=dict(base_sha256=base['sha256'],source_size=len(rom),
                target_size=len(result),ips_sha256=hashlib.sha256(us_patch).hexdigest(),
                verification='application IPS égale à la ROM française finale, octet pour octet')
            if args.rom_output:Path(args.rom_output).write_bytes(header+result)
            if jp_ips_output:
                jp_patch=make_ips(jp_rom,result)
                if apply_ips(jp_rom,jp_patch)!=result:
                    raise ValueError('Vérification interne du patch JP échouée.')
                Path(jp_ips_output).write_bytes(jp_patch)
                report['japanese_export']=dict(base_sha256=jp_base['sha256'],
                    source_size=len(jp_rom),target_size=len(result),
                    ips_sha256=hashlib.sha256(jp_patch).hexdigest(),
                    verification='application IPS égale à la ROM française finale, octet pour octet')
            if jp_rom_output:
                Path(jp_rom_output).write_bytes(jp_header+result)
            Path(args.ips).with_suffix('.build.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
            print(f"{report['translated']} champs insérés, {len(report['warnings'])} avertissements. Patch US sans en-tête copieur.")
            if jp_ips_output:print('IPS japonais créé et vérifié par réapplication : la ROM obtenue est identique à la ROM française US.')
            if jp_rom_output:print('ROM française complète générée pour la base japonaise (image finale identique à la version française US).')
            if report.get('cinema'):
                zones=', '.join(f"{name} ({len(section['writes'])} zones)" for name,section in sorted(report['cinema'].items()) if isinstance(section,dict) and 'writes' in section)
                print(f"Cinéma inclus dans le même IPS : {zones}.")
    except (ValueError,KeyError,IndexError,OSError) as exc:parser.exit(1,f'Erreur : {exc}\n')


if __name__=='__main__':main()
