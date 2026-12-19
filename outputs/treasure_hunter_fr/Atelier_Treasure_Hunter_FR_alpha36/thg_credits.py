"""Tiny credit font: native THG English Release glyphs plus matching extensions."""
from functools import lru_cache
from thg_lz import decompress

SOURCE_TEXT = 'THG·English Release 2002'
UPPER = {
 'A':'010/101/111/101/101','B':'110/101/110/101/110','C':'111/100/100/100/111',
 'D':'110/101/101/101/110','E':'111/100/111/100/111','F':'111/100/110/100/100',
 'G':'111/100/101/101/111','H':'101/101/111/101/101','I':'1/1/1/1/1',
 'J':'001/001/001/101/010','K':'101/101/110/101/101','L':'100/100/100/100/111',
 'M':'11111/10101/10101/10101/10101','N':'111/101/101/101/101',
 'O':'111/101/101/101/111','P':'110/101/110/100/100','Q':'111/101/101/111/001',
 'R':'111/101/111/110/101','S':'011/100/010/001/110','T':'111/010/010/010/010',
 'U':'101/101/101/101/111','V':'101/101/101/101/010',
 'W':'10101/10101/10101/10101/11111','X':'101/101/010/101/101',
 'Y':'101/101/010/010/010','Z':'111/001/010/100/111',
 '0':'010/101/101/101/010','1':'01/11/01/01/01','2':'110/001/010/100/111',
 '3':'110/001/010/001/110','4':'101/101/111/001/001','5':'111/100/110/001/110',
 '6':'011/100/111/101/111','7':'111/001/010/010/010','8':'111/101/111/101/111',
 '9':'111/101/111/001/110',
 '.':'0/0/0/0/1',',':'0/0/0/0/1/1',':':'0/1/0/1/0',
 '-':'000/000/111/000/000','!':'1/1/1/0/1','?':'110/001/010/000/010',
 "'":'1/1/0/0/0','·':'0/0/1/0/0',
}
LOWER = {
 'a':'0000/1110/1010/1010/1101','b':'100/110/101/101/110',
 'c':'000/111/100/100/111','d':'001/111/101/101/111',
 'e':'000/111/111/100/111','f':'011/010/111/010/010',
 'g':'000/111/101/101/111/001/111','h':'100/111/101/101/101',
 'i':'1/0/1/1/1','j':'01/00/01/01/01/01/10',
 'k':'100/101/110/101/101','l':'1/1/1/1/1',
 'm':'00000/11111/10101/10101/10101','n':'000/111/101/101/101',
 'o':'000/111/101/101/111','p':'000/110/101/101/110/100/100',
 'q':'000/111/101/101/111/001/001','r':'000/110/100/100/100',
 's':'00/11/10/01/11','t':'010/111/010/010/011',
 'u':'000/101/101/101/111','v':'000/101/101/101/010',
 'w':'00000/10101/10101/10101/11111','x':'000/101/010/101/101',
 'y':'000/101/101/111/001/111','z':'000/111/001/010/111',
}
ACCENTS = dict(zip('éèêëàâäîïôöùûüç', 'eeeeaaaiioouuuc'))


def pattern(value):
    rows = value.split('/')
    return len(rows[0]), {(x,y) for y,row in enumerate(rows) for x,v in enumerate(row) if v=='1'}


@lru_cache(maxsize=1)
def font(rom):
    result = {ch:pattern(value) for ch,value in {**UPPER,**LOWER}.items()}
    data,_ = decompress(rom,0x2FBC55)
    # Exact original glyphs, including its distinctive four-column a and g tail.
    native = {'T':(8,3),'H':(12,3),'G':(16,3),'·':(20,1),'E':(22,3),
              'n':(26,3),'g':(30,3),'l':(34,1),'i':(36,1),'s':(38,2),
              'h':(41,3),'R':(46,3),'e':(50,3),'a':(60,4),'2':(73,3),'0':(77,3)}
    for ch,(left,width) in native.items():
        points=set()
        for y in range(8):
            for x in range(width):
                source_x=left+x;tile=source_x//8;start=0x1000+tile*32
                color=sum(((data[start+(b//2)*16+y*2+b%2]>>(7-source_x%8))&1)<<b for b in range(4))
                if color:points.add((x,y))
        result[ch]=(width,points)
    for lower,base in ACCENTS.items():
        for ch,letter in ((lower,base),(lower.upper(),base.upper())):
            width,shape=result[letter]
            if lower=='ç':
                points=set(shape);points.update(((1,5),(0,6)))
            else:
                new_width=max(width,3);shift=(new_width-width)//2
                # Four-row lowercase bodies and five-row capitals leave room above.
                dy=3 if ch.isupper() else 2
                points={(x+shift,y+dy) for x,y in shape if y+dy<8 and not (base=='i' and y==0)}
                center=new_width//2;width=new_width
                if lower=='é':points.update(((center+1,0),(center,1)))
                elif lower in 'èàù':points.update(((center-1,0),(center,1)))
                elif lower in 'êâîôû':points.update(((center,0),(center-1,1),(center+1,1)))
                else:points.update(((center-1,0),(center+1,0)))
            result[ch]=(width,points)
    result['Œ']=pattern('11111/10100/11110/10100/11111')
    result['œ']=pattern('00000/11111/10110/10100/11111')
    return result


def layout(rom,text):
    glyphs=font(rom);cursor=0;points=set()
    for ch in text:
        if ch==' ':
            cursor+=1;continue
        if ch not in glyphs:
            raise ValueError('Petits crédits : caractère indisponible dans la police latine.')
        width,shape=glyphs[ch]
        points.update((cursor+x,y) for x,y in shape);cursor+=width+1
    width=max(0,cursor-1)
    if width>96:raise ValueError(f'Petits crédits : {width} pixels, maximum96.')
    return points,width
