"""Editable96x32 combat banner using the original four-color BG resource.

The48 cells use row-order tiles1..48; tile0 and unrelated tiles stay intact.
No palette, DMA size, engine hook or original resource pointer is changed.
"""
from pathlib import Path
from functools import lru_cache
import json,struct,hashlib
from thg_lz import decompress,compress_optimal

GRAPHICS=0x2FF02A
GRAPHICS_CAPACITY=592
MAP=0x2FF27A
MAP_CAPACITY=114
WIDTH=96
HEIGHT=32
IDENTIFIER='W000.message'
SOURCE_TEXT='BATTLE!!'
SOURCE_SHA256='e5b860ee648cdf3fee6e327d7c52f3f4189f9c8a566a7fec0828a68b91bf52c0'


def source_resources(rom):
    if struct.unpack_from('<3H',rom,0x2F801A)!=(0xF02A,0xF27A,0xF2EC):
        raise ValueError('Pointeurs du bandeau de combat incompatibles.')
    if hashlib.sha256(rom[GRAPHICS:MAP+MAP_CAPACITY]).hexdigest()!=SOURCE_SHA256:
        raise ValueError('Graphisme du bandeau de combat incompatible.')
    tiles,n=decompress(rom,GRAPHICS);tilemap,m=decompress(rom,MAP)
    if len(tiles)!=2304 or len(tilemap)!=512 or n!=GRAPHICS_CAPACITY or m!=MAP_CAPACITY:
        raise ValueError('Format du bandeau de combat incompatible.')
    if any(tiles[:32]) or any(tiles[49*32:]):
        raise ValueError('Tuiles réservées du bandeau incompatibles.')
    return tiles,tilemap


@lru_cache(maxsize=1)
def font():
    data=json.loads(Path(__file__).with_name('battle_banner_font.json').read_text(encoding='utf-8'))
    if data.get('format')!='thg-banner-2bit-font-1' or data.get('height')!=HEIGHT or data.get('max_width')!=WIDTH:
        raise ValueError('Police du bandeau incompatible.')
    for char,glyph in data['glyphs'].items():
        if len(char)!=1 or not 1<=glyph['advance']<=32 or not -8<=glyph['left']<=8 or not 0<=glyph['top']<HEIGHT:
            raise ValueError('Métrique de glyphe du bandeau invalide.')
        rows=glyph['rows']
        if len(rows)+glyph['top']>HEIGHT or any(len(row)>32 or set(row)-set('0123') for row in rows):
            raise ValueError('Pixels de glyphe du bandeau invalides.')
    return data['glyphs']


def layout(text):
    if '\n' in text or '\r' in text:raise ValueError('Bandeau de combat : une seule ligne.')
    glyphs=font();pixels={};pen=0
    for char in text:
        if char not in glyphs:raise ValueError('Bandeau : utiliser les capitales françaises et les signes disponibles, sans commande.')
        glyph=glyphs[char]
        for y,row in enumerate(glyph['rows']):
            for x,value in enumerate(row):
                if value!='0':
                    xy=(pen+glyph['left']+x,glyph['top']+y)
                    pixels[xy]=max(int(value),pixels.get(xy,0))
        pen+=glyph['advance']
    if not pixels:return 0,{}
    left=min(x for x,y in pixels);width=max(x for x,y in pixels)+1-left
    if width>WIDTH:raise ValueError(f'Bandeau de combat : {width} pixels, maximum {WIDTH}.')
    shift=(WIDTH-width)//2-left
    return width,{(x+shift,y):value for (x,y),value in pixels.items()}


def validate_text(value,text):
    if value!=IDENTIFIER:raise ValueError('Bandeau de combat inconnu.')
    if text==SOURCE_TEXT:return text.encode('utf-8'),[WIDTH]
    width,_=layout(text)
    return text.encode('utf-8'),[width]


def entries(rom,jp=None):
    graphics,tilemap=source_resources(rom);jtext='';jraw='';alignment='none'
    if jp is not None:
        gstart=0x2F0000+struct.unpack_from('<H',jp,0x2F801A)[0];mstart=0x2F0000+struct.unpack_from('<H',jp,0x2F801C)[0]
        g,n=decompress(jp,gstart);m,k=decompress(jp,mstart)
        jraw=(jp[gstart:gstart+n]+jp[mstart:mstart+k]).hex()
        if g==graphics and m==tilemap:jtext=SOURCE_TEXT;alignment='identical_native_bitmap'
    return [dict(id=IDENTIFIER,family='battle_banner',category='combat_messages',kind='message',
                 record_id=0,game_id=None,pointer_offset=None,offset=GRAPHICS,length=GRAPHICS_CAPACITY+MAP_CAPACITY,
                 raw_hex=rom[GRAPHICS:MAP+MAP_CAPACITY].hex(),english=SOURCE_TEXT,subject='Grand bandeau d’ouverture du combat',
                 japanese=jtext,jp_raw_hex=jraw,jp_alignment=alignment,references=[],controls=[],confidence='observed',
                 build_support='compressed_battle_banner',active=True,french='',status='todo',
                 note='Graphique COMBAT ! : capitales françaises,96 pixels maximum. Police grasse inclinée, palette native. La place compressée est vérifiée à l’export. Le bitmap original japonais porte aussi BATTLE!!.')]


def build(rom,text):
    original,map_source=source_resources(rom);validate_text(IDENTIFIER,text)
    if text==SOURCE_TEXT:
        return [(GRAPHICS,rom[GRAPHICS:GRAPHICS+GRAPHICS_CAPACITY]),(MAP,rom[MAP:MAP+MAP_CAPACITY])],dict(width=WIDTH,original_bitmap=True)
    width,pixels=layout(text);tiles=bytearray(original);tilemap=bytearray(map_source)
    for index in range(48):
        ty,tx=divmod(index,12);tile=index+1;raw=bytearray(32)
        for y in range(8):
            for x in range(8):
                value=pixels.get((tx*8+x,ty*8+y),0)
                for plane in range(4):raw[(plane//2)*16+y*2+plane%2]|=((value>>plane)&1)<<(7-x)
        tiles[tile*32:(tile+1)*32]=raw
        offset=((ty+3)*32+tx+10)*2;word=struct.unpack_from('<H',tilemap,offset)[0]
        struct.pack_into('<H',tilemap,offset,(word&~1023)|tile)
    packed=compress_optimal(tiles);maps=compress_optimal(tilemap)
    if len(packed)>GRAPHICS_CAPACITY or len(maps)>MAP_CAPACITY:
        raise ValueError('Bandeau de combat : place compressée insuffisante ; raccourcir ou retoucher le libellé.')
    return [(GRAPHICS,packed+b'\xff'*(GRAPHICS_CAPACITY-len(packed))),(MAP,maps+b'\xff'*(MAP_CAPACITY-len(maps)))],dict(width=width,graphics_compressed=len(packed),map_compressed=len(maps),original_bitmap=False)
