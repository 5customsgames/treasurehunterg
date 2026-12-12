"""Bounded inventory command bitmaps with ROM-to-VRAM font switching.

The native 4096-byte page is retained. The inventory page borrows settings
word cells and is restored by the native menu-pop/root-close paths.
"""
import hashlib
import struct
import thg_interface as ui
from thg_lz import decompress, compress_optimal

TABLE=0x16A63
TABLE_END=0x16A95
SOURCE_END=0x16AC5
SOURCE_BLOCK_SHA256='af6ddf3f5815cad085f621f4feec58d8cdda4d8c357607bdc6460e0338245582'
MAP=ui.MAP
FONT=ui.FONT
FONT_BANK=0x3F8000
HOOKS=((0x169A4,bytes.fromhex('ade3188980'),0x82E9A9,False),
       (0x10096,bytes.fromhex('a90522188088'),0x82809C,True),
       (0x1024A,bytes.fromhex('641d641f6425'),0x828250,True))
# English bitmap label, Japanese meaning, source offset, recommended French.
FIELDS=(('USE','そうび',0x16A95,'ÉQUIPER'),('USE','はずす',0x16A99,'RETIRER'),
        ('USE','はく',0x16A9D,'ENFILER'),('USE','ぬぐ',0x16AA1,'ENLEVER'),
        ('Go','きる',0x16AA5,'REVÊTIR'),('USE','のむ',0x16AA9,'BOIRE'),
        ('USE','つかう',0x16AAD,'UTILISER'),('USE','たべる',0x16AB1,'MANGER'),
        ('USE','はなつ',0x16AB5,'RELÂCHER'),('AIo','あける',0x16AB9,'OUVRIR'),
        ('HAND','わたす',None,'DONNER'),('TOSS','なげる',None,'LANCER'),
        ('DROP','すてる',0x16AC1,'JETER'))
STATIC={10:(0x170,(0x82,0x83)),11:(0x1E4,(0x88,0x89)),12:(0x1F0,(0x85,0x86))}
POOL=tuple(p+c for p in (0x40,0x60,0x80,0xA0) for c in range(16) if p+c>=0x44)
SLOTS=tuple(tuple(POOL[i*4:i*4+4]) for i in range(13))


def identifier(index):return f'V{index:03d}.message'
def index_of(value):
    for i in range(13):
        if identifier(i)==value:return i
    raise ValueError('Commande graphique d’inventaire inconnue.')

def maximum(value):return 32 if index_of(value)<10 else 24


def source_guard(rom):
    if hashlib.sha256(rom[TABLE:SOURCE_END]).hexdigest()!=SOURCE_BLOCK_SHA256:
        raise ValueError('Table des verbes d’inventaire incompatible.')
    font,tilemap=ui.source_resources(rom)
    for offset,expected,_,_ in HOOKS:
        if rom[offset:offset+len(expected)]!=expected:
            raise ValueError('Point de chargement/restauration de police incompatible.')
    for _,(offset,old) in STATIC.items():
        for y in (0,1):
            expected=tuple(0x2200+c+y*16 for c in old)+(0x210F,)
            if struct.unpack_from('<3H',tilemap,offset+y*64)!=expected:
                raise ValueError('Référence de commande d’inventaire incompatible.')
    return font,tilemap


def entries(rom,jp=None):
    source_guard(rom);result=[]
    for i,(english,japanese,offset,_) in enumerate(FIELDS):
        source=MAP if offset is None else offset
        length=1540 if offset is None else 4
        refs=[p for p in range(TABLE,TABLE_END,2) if offset is not None and 0x10000+(struct.unpack_from('<H',rom,p)[0]&32767)==offset] if i<10 else []
        result.append(dict(id=identifier(i),family='inventory_commands',category='menus',kind='message',
                           record_id=i,game_id=None,pointer_offset=None,offset=source,length=length,
                           raw_hex=rom[source:source+length].hex(),english=english,subject=f'Inventaire : {japanese} — {FIELDS[i][3]}',
                           japanese=japanese,jp_raw_hex=jp[offset:offset+4].hex() if jp is not None and offset is not None else '',
                           jp_alignment='same_index' if jp is not None else 'documented_native_reference',references=refs,controls=[],
                           confidence='observed' if i in (0,2,5,8,10,11,12) else 'source_alignment',
                           build_support='inventory_command_graphics',active=True,french='',status='todo',
                           note=f'Commande contextuelle : {32 if i<10 else 24} pixels maximum. Capitales françaises accentuées. Le japonais distingue des verbes regroupés sous USE dans la version anglaise.'))
    return result


def validate_text(value,text):
    i=index_of(value)
    if text==FIELDS[i][0]:return text.encode('utf-8'),[24 if i<10 else 16]
    width,_=ui.layout(text,True)
    if width>maximum(value):raise ValueError(f'Inventaire : {width} pixels, maximum {maximum(value)}.')
    return text.encode('utf-8'),[width]


class Assembler:
    def __init__(self):self.code=bytearray();self.labels={};self.branches=[]
    def emit(self,value):self.code.extend(bytes.fromhex(value))
    def label(self,name):self.labels[name]=len(self.code)
    def branch(self,opcode,name,long=False):
        self.emit(opcode+('0000' if long else '00'));self.branches.append((len(self.code)-(2 if long else 1),name,2 if long else 1))
    def finish(self):
        for pos,name,size in self.branches:
            distance=self.labels[name]-(pos+size)
            if size==1 and not -128<=distance<=127:raise ValueError('Branche graphique hors limites.')
            self.code[pos:pos+size]=distance.to_bytes(size,'little',signed=True)
        return bytes(self.code)


def cpu(pc):return ((0x80+pc//0x8000)<<16)|0x8000|(pc%0x8000)


def font_helper(raw_descriptor,converted_descriptor,raw_source,converted_source,original,back,conditional):
    descriptor_bank=raw_descriptor>>16
    if descriptor_bank!=converted_descriptor>>16 or descriptor_bank&0x40:
        raise ValueError('Les descripteurs DMA doivent être dans une banque à miroir WRAM bas.')
    if raw_source>>16!=converted_source>>16:raise ValueError('Sources de police réparties sur deux banques.')
    # Native B5C9 sets DBR to the descriptor bank and uses absolute low-RAM stores.
    # Descriptors in FF would silently write to ROM instead of the DMA queue.
    a=Assembler();a.emit('08 c230 48 da 5a 8b e230 a97e48ab')
    if conditional:
        a.emit('ad7f18 c90a');a.branch('f0','active');a.emit('c90c');a.branch('f0','active')
        a.emit('ae8818 e010');a.branch('90','loop');a.emit('a210');a.label('loop');a.emit('ca');a.branch('30','skip')
        a.emit('bd8918 c90a');a.branch('f0','active');a.emit('c90c');a.branch('f0','active');a.branch('80','loop')
        a.label('skip');a.branch('82','registers',True);a.label('active')
    for address in range(0x3B,0x4D):a.emit(f'a5{address:02x}48')
    a.emit('ad0018 8901');a.branch('f0','world')
    for descriptor,source,label in ((raw_descriptor,raw_source,'raw'),(converted_descriptor,converted_source,'world')):
        if label=='world':a.label('world')
        a.emit(f'a9{descriptor&255:02x}853b a9{descriptor>>8&255:02x}853c c220 a9'+(source&65535).to_bytes(2,'little').hex()+'853e e220')
        if label=='raw':a.branch('80','queue')
    a.label('queue');a.emit(f'a9{descriptor_bank:02x}853d a50e8541 a56b c23029ff00 c94000');a.branch('90','bounded');a.emit('a94000');a.label('bounded');a.emit('aa')
    # The native queue executes backwards. Coalesce our same-page ROM transfers,
    # so a later restore/load wins without two 4KiB jobs in one vertical blank.
    a.label('scan');a.emit('caca');a.branch('30','enqueue')
    for address,value in ((0x0460,0x7000),(0x0560,0x1000),(0x04A0,0x1801),(0x0520,0x8000|(raw_source>>16))):
        a.emit('bd'+address.to_bytes(2,'little').hex()+'c9'+value.to_bytes(2,'little').hex());a.branch('d0','scan')
    # Only the source offset changes; its 16-bit store is atomic against NMI.
    a.emit('a53e9de004 e230 a541c50e');a.branch('d0','enqueue');a.branch('82','queued',True)
    a.label('enqueue');a.emit('e23022c9b580');a.label('queued')
    for address in reversed(range(0x3B,0x4D)):a.emit(f'6885{address:02x}')
    a.label('registers');a.emit('c230 ab7afa6828');a.label('restored');a.code.extend(original)
    a.emit('5c'+back.to_bytes(3,'little').hex())
    return a.finish(),a.labels


def _converted(font):return bytes(v|(~font[i+1]&255) if i%2==0 else v for i,v in enumerate(font))

def _codes(columns):return bytes((c//32)*16+0x40+c%16+1 for c in columns)


def build(rom,selected,resources,near_font,near_stream):
    """Return merged map/font resources, protected writes and reproducible metadata."""
    source_guard(rom);by_id={row['id']:row for row in selected}
    for row in selected:validate_text(row['id'],row['french'])
    compiled=dict(resources);normal,_=decompress(compiled[FONT]);tilemap,_=decompress(compiled[MAP])
    if len(normal)!=4096 or len(tilemap)!=4080:raise ValueError('Format de police/carte standard incompatible.')
    primary,_=decompress(rom,0x2F8020);variant=bytearray(normal);tilemap=bytearray(tilemap)
    def glyph_bytes(tile):
        if 0x100<=tile<0x200:return primary[(tile-0x100)*16:(tile-0x100+1)*16]
        if 0x200<=tile<0x300:return normal[(tile-0x200)*16:(tile-0x200+1)*16]
        raise ValueError('Glyphe de repli hors de la police native.')
    for i,(_,_,offset,_) in enumerate(FIELDS):
        columns=SLOTS[i]
        for c in columns:
            for tile in (c,c+16):variant[tile*16:(tile+1)*16]=bytes(16)
        row=by_id.get(identifier(i))
        if row and row['french']!=FIELDS[i][0]:
            ui.paint(variant,row['french'],columns[:4 if i<10 else 3],True)
        elif i in STATIC:
            for dest,old in zip(columns,STATIC[i][1]):
                for y in (0,1):variant[(dest+y*16)*16:(dest+y*16+1)*16]=normal[(old+y*16)*16:(old+y*16+1)*16]
        else:
            for dest,code in zip(columns,rom[offset:offset+3]):
                if code==0x11:continue
                n=code-1;tile=(n&15)+(n&0xFFF0)*2+0x180
                for y in (0,1):variant[(dest+y*16)*16:(dest+y*16+1)*16]=glyph_bytes(tile+y*16)
    writes=[]
    def allocate(data,label,allocator):
        address=allocator.allocate(len(data));writes.append((address,bytes(data),label));return address
    data_addresses=[allocate(data,label,near_font) for data,label in [(variant,'inventory_raw'),(_converted(variant),'inventory_converted'),(normal,'normal_raw'),(_converted(normal),'normal_converted')]]
    descriptors=[]
    for address in data_addresses:
        record=bytes.fromhex('01011800100070')+cpu(address).to_bytes(3,'little')+b'\x80'
        descriptors.append(allocate(record,'font_dma_descriptor',near_stream))
    hook_info=[]
    for n,(offset,original,back,conditional) in enumerate(HOOKS):
        choice=0 if n==0 else 2
        code,labels=font_helper(cpu(descriptors[choice]),cpu(descriptors[choice+1]),cpu(data_addresses[choice]),cpu(data_addresses[choice+1]),original,back,conditional)
        body=allocate(code,'font_helper',near_font)
        writes.append((offset,b'\x5c'+cpu(body).to_bytes(3,'little')+b'\xea'*(len(original)-4),'font_hook'))
        hook_info.append(dict(hook_pc=offset,hook_cpu=cpu(offset),body_cpu=cpu(body),restored_cpu=cpu(body)+labels['restored'],bytes=len(code),original=original.hex(),return_cpu=back))
    pointers={}
    for i in range(10):
        data=_codes(SLOTS[i])+b'\xff';address=allocate(data,'inventory_verb_stream',near_stream);pointers[FIELDS[i][2]]=cpu(address)&0xFFFF
    for pointer in range(TABLE,TABLE_END,2):
        source=0x10000+(struct.unpack_from('<H',rom,pointer)[0]&0x7FFF)
        if source in pointers:writes.append((pointer,struct.pack('<H',pointers[source]),'inventory_verb_pointer'))
    writes.append((0x16AC1,_codes(SLOTS[12][:3])+b'\xff','discard_stream'))
    for i,(offset,_) in STATIC.items():
        for y in (0,1):
            for n,c in enumerate(SLOTS[i][:3]):struct.pack_into('<H',tilemap,offset+y*64+n*2,0x2200+c+y*16)
    packed=compress_optimal(tilemap)
    if len(packed)>ui.MAP_CAPACITY:raise ValueError('Carte de commandes trop grande après compression.')
    compiled[MAP]=packed
    details=dict(font_bytes=4096,slots=SLOTS,data_addresses=data_addresses,descriptors=descriptors,hooks=hook_info,
                 source_pointer_groups=pointers,map_compressed_bytes=len(packed),font_strategy='ROM DMA; raw in battle, converted in world; restore on native modal pop/root close')
    return list(compiled.items()),writes,details
