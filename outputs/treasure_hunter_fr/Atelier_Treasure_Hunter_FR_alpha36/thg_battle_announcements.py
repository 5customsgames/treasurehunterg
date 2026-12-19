"""Guarded direct-pointer battle announcements and contextual pixel centering."""
import hashlib
from thg_codec import Decoder, encode, special_tokens, japanese_view, glyph_width, pc_to_cpu
from thg_inventory_commands import Assembler

TEXT_REGION=(0x278A8,0x27E7C)
HOOK=0x263AE
ORIGINAL=bytes.fromhex('22caffdf')
SETUP=0x2778C
SETUP_BYTES=bytes.fromhex('a9c08dc118a9f78dc218a9848dc318220de384a901225d87aa900aa9948dc118a9f88dc218a9848dc318a9088dca18220de3846b')
FIELDS=(('N000.message',0x277C0,16,(0x2778D,0x27792),'Niveau de grille'),
        ('N001.message',0x27894,20,(0x277A8,0x277AD),'Consigne d’ouverture du combat'))
SIGNATURES=('7cf9db3ca4514fb3924c8a2c3fe9e91b7102737bbcd0c9fc7aca2e59ffe7b315', '757d9fcc322c3dbb38da878379df57a5ac18bceac2da61dac4a76825533beadb')


def guard(rom):
    if rom[HOOK:HOOK+4]!=ORIGINAL or rom[SETUP:SETUP+len(SETUP_BYTES)]!=SETUP_BYTES:
        raise ValueError('Routine des annonces de combat incompatible.')
    for (_,start,length,_,_),signature in zip(FIELDS,SIGNATURES):
        if hashlib.sha256(rom[start:start+length]).hexdigest()!=signature:
            raise ValueError('Source d’annonce de combat incompatible.')


def entries(rom,jp=None,kanji=None):
    guard(rom);decoder=Decoder(rom);result=[]
    for i,(identifier,start,length,operands,subject) in enumerate(FIELDS):
        decoded=decoder.decode(start);jtext='';jraw=''
        if jp is not None:
            jtext,n=japanese_view(jp,start,kanji);jraw=jp[start:start+n].hex()
        result.append(dict(id=identifier,family='battle_announcements',category='combat_messages',kind='message',
                           record_id=i,game_id=None,pointer_offset=None,offset=start,length=length,
                           raw_hex=rom[start:start+length].hex(),english=decoded['text'],subject=subject,
                           japanese=jtext,jp_raw_hex=jraw,jp_alignment='same_offset_native_pointer' if jtext else 'none',
                           references=decoded['refs'],controls=decoded['controls'],confidence='observed',
                           build_support='direct_announcement',active=True,french='',status='todo',
                           note='Annonce centrée, une ligne de224 pixels maximum. Garder F8:1E en tête et la variable du niveau. Le centrage est indépendant des autres messages.'))
    return result


def validate(row,rom,font,widths):
    if row['id'] not in {f[0] for f in FIELDS}:raise ValueError('Annonce de combat inconnue.')
    text=row['french']
    if not text.startswith('<F8:1E>'):
        raise ValueError('Annonce : conserver <F8:1E> au tout début du texte.')
    if special_tokens(text)!=special_tokens(row['english']):
        raise ValueError('Annonce : conserver les commandes et la variable du niveau dans le même ordre.')
    raw=encode(text)
    if any(v in (254,255) for v in raw):raise ValueError('Terminateur interdit dans une annonce.')
    measured=widths(raw,rom,font)
    if len(measured)!=1:raise ValueError('Annonce de combat : une seule ligne.')
    if measured[0]>224:raise ValueError('Annonce de combat : maximum224 pixels, nombre compris.')
    if len(raw)>240:raise ValueError('Annonce de combat : maximum240 octets.')
    return raw,measured


def build(rom,selected,font,widths,near_text,near_code):
    guard(rom);writes=[];texts=[];columns=None;table=None
    def allocate(raw,label,allocator):
        address=allocator.allocate(len(raw));writes.append((address,bytes(raw),label));return address
    for row in selected:
        raw,measured=validate(row,rom,font,widths);field=next(f for f in FIELDS if f[0]==row['id'])
        address=allocate(raw+b'\xff','announcement_text',near_text)
        target=pc_to_cpu(address)
        if target>>16!=0x84:raise ValueError('Les annonces doivent rester en banque84.')
        for operand,value in zip(field[3],(target&255,target>>8&255)):
            writes.append((operand,bytes([value]),'announcement_pointer'))
        item=dict(id=row['id'],source_pc=field[1],body_pc=address,body_cpu=target,widths=measured,operands=field[3])
        if row['id']=='N000.message':
            maximum_digits=3*max(glyph_width(rom,g,font) for g in range(1,11))
            base_width=measured[0]-maximum_digits
            columns=bytes(max(0,min(15,(248-base_width-sum(glyph_width(rom,int(digit)+1,font) for digit in str(value)))//16)) for value in range(256))
            table=allocate(columns,'announcement_columns',near_code);item['base_width']=base_width
        else:item['column']=max(0,min(15,(248-measured[0])//16))
        texts.append(item)
    a=Assembler();a.emit(ORIGINAL.hex()+'08c23048da5a8be230a97e48ab adc318c984');a.branch('d0','done');a.emit('c220 adc118')
    for i,item in enumerate(texts):
        a.emit('c9'+((item['body_cpu']+2)&65535).to_bytes(2,'little').hex());a.branch('f0','item'+str(i))
    a.branch('80','done')
    for i,item in enumerate(texts):
        a.label('item'+str(i))
        if item['id']=='N000.message':a.emit('adf30129ff00aa e220 bf'+pc_to_cpu(table).to_bytes(3,'little').hex()+'8dc918')
        else:a.emit('e220 a9'+bytes([item['column']]).hex()+'8dc918')
        a.branch('80','done')
    a.label('done');a.emit('c230ab7afa6828');a.label('restored');a.emit('6b');code=a.finish()
    body=allocate(code,'announcement_center_helper',near_code)
    writes.append((HOOK,b'\x22'+pc_to_cpu(body).to_bytes(3,'little'),'announcement_center_hook'))
    details=dict(texts=texts,hook_pc=HOOK,helper_pc=body,helper_cpu=pc_to_cpu(body),helper_bytes=len(code),
                 native_complete_cpu=pc_to_cpu(body)+4,restored_cpu=pc_to_cpu(body)+a.labels['restored'],
                 columns_pc=table,original_center_call=ORIGINAL.hex(),origin_pixels=8,
                 strategy='Direct bank84 text pointers; contextual center after original native routine; 8-bit numeric width table')
    return writes,details
