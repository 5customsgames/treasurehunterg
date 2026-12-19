"""Text engine analysis for the exact supplied Treasure Hunter G English ROM.

F8 command sizes come from the engine table at PC 0264C6. Event roots found
by scanning 0F are candidates until supported by a trace or manual review.
"""
from pathlib import Path
import hashlib
import struct
import zipfile
import re
from thg_tool import SOURCE_SHA256, extract as extract_tables, GLYPHS as BASIC

JP_SHA256 = '683f5755fdce9c073561d5907f9182884eb203d4e52f84488440dd8dd8223005'
FONT = 0x109f00
GLYPHS = {**BASIC, **{i: str(i-1) for i in range(1,11)},
          0x0b:'?', 0x0c:'!', 0x0d:'+', 0x0e:'−', 0x4c:':',
          0x59:'(', 0x5a:')', 0x68:'"', 0x69:'#', 0x6a:'$',
          0x6b:'%', 0x6c:'/', 0x6d:';', 0x6e:'<', 0x6f:'>',
          0x70:'=', 0x71:'[', 0x72:']', 0x73:'{', 0x74:'}',
          0x75:'\\', 0x76:'|', 0x77:"'s", 0x49:'&', 0x4a:'*'}
REVERSE = {v:k for k,v in GLYPHS.items() if len(v)==1}
ACCENTS = 'éèêëàâäîïôöùûüçœÉÈÊËÀÂÄÎÏÔÖÙÛÜÇŒ'
FR_CODES = {ch:0xb0+i for i,ch in enumerate(ACCENTS)}
COMMAND_LENGTH = {0:0,2:2,4:4,6:3,8:3,10:1,12:1,14:0,16:1,
                  18:0,20:0,22:1,24:0,26:1,28:0,30:0,32:1}
KANA = 'あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわをん'
SMALL = 'ぁぃぅぇぉゃゅょっ'
VOICED = 'がぎぐげござじずぜぞだぢづでどばびぶべぼぱぴぷぺぽ'
JP_GLYPHS = {**{i:str(i-1) for i in range(1,11)}, 11:'？',12:'！',13:'＋',14:'ー',17:'　'}
JP_GLYPHS.update({0x12+i:ch for i,ch in enumerate(KANA+SMALL+VOICED)})
JP_GLYPHS.update({0x62+i:chr(ord(ch)+0x60) for i,ch in enumerate(KANA+SMALL+VOICED)})


def load_rom(path, japanese=False):
    path=Path(path)
    if path.suffix.lower()=='.zip':
        with zipfile.ZipFile(path) as archive:
            names=[n for n in archive.namelist() if n.lower().endswith(('.sfc','.smc'))]
            if len(names)!=1: raise ValueError('Le ZIP doit contenir exactement une ROM.')
            raw=archive.read(names[0])
    else: raw=path.read_bytes()
    header=raw[:512] if len(raw)%0x8000==512 else b''
    rom=raw[len(header):]
    expected=JP_SHA256 if japanese else SOURCE_SHA256
    if hashlib.sha256(rom).hexdigest()!=expected: raise ValueError('Empreinte de la ROM source incorrecte.')
    return header,rom


def pc_to_cpu(pc):
    return (0x80+pc//0x8000)*0x10000+0x8000+pc%0x8000


def cpu_to_pc(cpu):
    bank=cpu>>16; addr=cpu&0xffff
    if addr<0x8000 or bank in (0x7e,0x7f): raise ValueError('Adresse hors ROM LoROM.')
    return (bank&0x7f)*0x8000+(addr&0x7fff)


def font_rows(rom,code):
    return list(struct.unpack_from('<11H',rom,FONT+(code-1)*22))


def french_font(rom):
    """Use empty glyphs B0..CF, with accents derived from the existing font."""
    result={}
    basechars={'é':'e','è':'e','ê':'e','ë':'e','à':'a','â':'a','ä':'a',
               'î':'i','ï':'i','ô':'o','ö':'o','ù':'u','û':'u','ü':'u','ç':'c'}
    for ch,code in FR_CODES.items():
        if any(font_rows(rom,code)): raise ValueError(f'Glyphe {code:02X} déjà occupé.')
        lower=ch.lower()
        if lower=='œ':
            # Explicit 8-pixel ligature in the same 11-row cell.
            rows=([0x6f00,0x9800,0x9800,0x9e00,0x9800,0x9800,0x9800,0x9800,0x6f00,0,0]
                  if ch.isupper() else [0,0,0,0x7600,0x9900,0x9f00,0x9000,0x9900,0x7600,0,0])
        else:
            base=basechars[lower]
            rows=font_rows(rom,REVERSE[base.upper() if ch.isupper() else base])
            occupied=0
            for value in rows:occupied|=value
            columns=[i for i in range(16) if occupied&(1<<(15-i))]
            center=(min(columns)+max(columns))//2
            bit=lambda column:1<<(15-column)
            if lower=='ç':
                rows[9]=0x1000; rows[10]=0x2000
            else:
                if ch.isupper():
                    # Preserve the baseline; reduce a nine-row capital to seven rows.
                    rows=[0,0]+[rows[i] for i in (0,1,2,4,5,7,8)]+[0,0]
                if base=='i': rows[0]=0; rows[1]=0
                if lower=='é': rows[0]=bit(center+1);rows[1]=bit(center)
                elif lower in 'èàù': rows[0]=bit(center-1);rows[1]=bit(center)
                elif lower in 'ëäïöü': rows[0]=bit(center-1)|bit(center+1);rows[1]=0
                else: rows[0]=bit(center);rows[1]=bit(center-1)|bit(center+1)
        result[code]=struct.pack('<11H',*rows)
    return result


def glyph_width(rom,code,font=None):
    raw=font.get(code) if font else None
    rows=struct.unpack('<11H',raw) if raw else font_rows(rom,code)
    occupied=0
    for row in rows: occupied|=row
    if occupied==0: occupied=0xf000  # Engine's four-pixel blank + one-pixel spacing.
    trailing=(occupied & -occupied).bit_length()-1
    return 17-trailing


class Decoder:
    def __init__(self,rom):
        self.rom=rom
        self.refs={e['id']:e for e in extract_tables(rom)['entries']}
        for sub,n in COMMAND_LENGTH.items():
            if struct.unpack_from('<H',rom,0x264c8+sub*2)[0]!=n:
                raise ValueError('Table des commandes différente de celle analysée.')

    def decode(self,start,limit=768,depth=0,raw=None):
        if depth>8: raise ValueError('Référence récursive.')
        data=self.rom[start:start+limit] if raw is None else raw
        i=0; parts=[]; refs=[]; opaque=[]; controls=[]
        while i<len(data):
            v=data[i];i+=1
            if v in (0xff,0xfe):
                return dict(text=''.join(parts),length=i,terminator=v,refs=refs,
                            opaque=opaque,controls=controls)
            if v==0: parts.append('\n');continue
            if v==0xf8:
                sub=data[i];n=COMMAND_LENGTH[sub]
                arg=data[i:i+n+1]
                if len(arg)!=n+1: raise ValueError('Commande tronquée.')
                token='<F8:'+arg.hex().upper()+'>'
                parts.append(token);controls.append(token);i+=n+1
                continue
            if v in (0xfd,0xfb,0xfa,0xf9) or 0xe4<=v<=0xf7:
                ref=f'{v:02X}:{data[i]:02X}';i+=1
                entry=self.refs[ref]
                child=self.decode(0,depth=depth+1,raw=bytes.fromhex(entry['raw_hex'])+b'\xff')
                parts.append(child['text']);refs.append(ref);refs.extend(child['refs'])
                opaque.extend(child['opaque']);controls.extend(child['controls']);continue
            if v==0xfc:
                token=f'<FC:{data[i]:02X}>';i+=1;parts.append(token);opaque.append(token);continue
            if v in GLYPHS: parts.append(GLYPHS[v]);continue
            if 0x78<=v<=0x91: parts.append(chr(v-0x78+65));continue
            if 0x92<=v<=0xab: parts.append(chr(v-0x92+97));continue
            token=f'<BYTE:{v:02X}>';parts.append(token);opaque.append(token)
        raise ValueError('Terminateur absent.')


def japanese_view(rom,start,kanji=None,limit=768,depth=0):
    """Partial character table: unidentified kanji stay explicit, never guessed."""
    if depth>8:raise ValueError('Dictionnaire JP récursif.')
    kanji=kanji or {};i=start;out=[]
    while i<min(len(rom),start+limit):
        v=rom[i];i+=1
        if v in (0xff,0xfe):return ''.join(out),i-start
        if v==0:out.append('\n');continue
        if v==0xf8:
            sub=rom[i]
            if sub not in COMMAND_LENGTH:raise ValueError('Commande JP inconnue.')
            n=COMMAND_LENGTH[sub];out.append('<F8:'+rom[i:i+n+1].hex().upper()+'>');i+=n+1;continue
        if 0xf9<=v<=0xfc:
            code=(v-0xf8)*256+rom[i];i+=1
            out.append(kanji.get(f'{code:03X}',f'<J:{code:03X}>'));continue
        if v==0xfd:
            index=rom[i];i+=1
            if index>=35: raise ValueError('Index du dictionnaire JP hors table.')
            ptr=struct.unpack_from('<H',rom,0x2473f0+index*2)[0]
            word,_=japanese_view(rom,0x240000+ptr-0x8000,kanji,limit,depth+1)
            out.append(word);continue
        out.append(JP_GLYPHS.get(v,kanji.get(f'{v:03X}',f'<J:{v:03X}>')))
    raise ValueError('Texte JP tronqué.')


def encode(text):
    text=text.replace('\r\n','\n').replace('’',"'").replace('…','...')
    data=bytearray();i=0
    while i<len(text):
        if text.startswith('<F8:',i):
            m=re.match(r'<F8:([0-9A-Fa-f]+)>',text[i:])
            if not m:raise ValueError('Marqueur F8 invalide.')
            arg=bytes.fromhex(m[1]);sub=arg[0]
            if sub not in COMMAND_LENGTH or len(arg)!=COMMAND_LENGTH[sub]+1:raise ValueError('Arguments de commande F8 incorrects.')
            data.extend(b'\xf8'+arg);i+=len(m[0]);continue
        if text.startswith(('<FC:','<BYTE:','<ICON:'),i):
            m=re.match(r'<(FC|BYTE|ICON):([0-9A-Fa-f]{2})>',text[i:])
            if not m:raise ValueError('Marqueur octet invalide.')
            if m[1]=='FC':data.append(0xfc)
            data.append(int(m[2],16));i+=len(m[0]);continue
        ch=text[i]
        if ch=='\n':data.append(0)
        elif ch in FR_CODES:data.append(FR_CODES[ch])
        elif ch in REVERSE:data.append(REVERSE[ch])
        else:raise ValueError(f'Caractère non géré : {ch!r}')
        i+=1
    return bytes(data)


def special_tokens(text):
    return re.findall(r'<(?:F8|FC|BYTE|ICON):[0-9A-Fa-f]+>',text)
