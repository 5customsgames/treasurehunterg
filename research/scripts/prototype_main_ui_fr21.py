"""Prototype: reuse verified blank font columns without growing UI resources."""
import sys,struct,json
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress,compress_optimal
PATTERNS={'O':['111','101','101','101','101','101','111'],'B':['110','101','101','110','101','101','110'],'J':['01','01','01','01','01','11','11'],'E':['111','100','100','111','100','100','111'],'T':['111','010','010','010','010','010','010'],'S':['111','100','100','111','001','001','111'],'A':['111','101','101','111','101','101','101'],'L':['10','10','10','10','10','10','11'],'N':['111','101','101','101','101','101','101'],'R':['110','101','101','110','101','101','101'],'G':['111','100','100','101','101','101','111'],'Q':['111','101','101','101','101','101','111'],'U':['101','101','101','101','101','101','111'],'I':['1']*7}
FIELDS=[('OBJETS',[0x20,0x21,0x22],[0x144,0x444]),('TALENTS',[0x23,0x24,0x25,0x26],[0x4c4]),('RÉGLER',[0x28,0x29,0x2a],[0x544]),('QUITTER',[0x2b,0x2c,0x2d,0x27],[0x5c4])]

def paint(font,text,columns):
 points=set();cursor=1
 for ch in text:
  base='E' if ch=='É' else ch;pat=PATTERNS[base];width=len(pat[0]);rows=[pat[i] for i in [0,1,1,2,2,3,4,4,5,5,6]]
  for y,line in enumerate(rows):
   for x,z in enumerate(line):
    if z=='1':points.add((cursor+x,3+y))
  if ch=='É':points.update([(cursor+2,0),(cursor+1,1)])
  if ch=='Q':points.add((cursor+2,14))
  cursor+=width+1
 width=cursor;assert width<=len(columns)*8,(text,width);print(text,width,'capacity',len(columns)*8)
 pixels={}
 for x,y in points:
  for dx in [-1,0,1]:
   for dy in [-1,0,1]:
    if 0<=x+dx<len(columns)*8 and 0<=y+dy<16:pixels[(x+dx,y+dy)]=2
 for xy in points:pixels[xy]=3
 for y in range(16):
  for x in range(len(columns)*8):
   tile=columns[x//8]+(y//8)*16;a=tile*16+y%8*2;mask=128>>(x%8);z=pixels.get((x,y),0)
   for bit in range(2):font[a+bit]=(font[a+bit]&(255^mask))|(mask if z&(1<<bit) else 0)
 return width
r=Path('work/roms/en.sfc').read_bytes();font,fn=decompress(r,0x2f89be);font=bytearray(font);tilemap,mn=decompress(r,0x2f9bb2);tilemap=bytearray(tilemap)
for text,columns,refs in FIELDS:
 paint(font,text,columns)
 for off in refs:
  for dy in [0,1]:
   for j,col in enumerate(columns):struct.pack_into('<H',tilemap,off+dy*64+j*2,0x2200+col+dy*16)
f=compress_optimal(font);m=compress_optimal(tilemap);print('packed',len(f),fn,len(m),mn);Path('work/main_ui_font_fr21.bin').write_bytes(font);Path('work/main_ui_map_fr21.bin').write_bytes(tilemap)
if len(f)<=2656 and len(m)<=1585:
 out=bytearray(Path('work/treasure_hunter_fr_alpha20_candidate.sfc').read_bytes());out[0x2f89be:0x2f89be+len(f)]=f;out[0x2f9bb2:0x2f9bb2+len(m)]=m;Path('work/diagnostics/alpha21_main_ui_fr.sfc').write_bytes(out)
else:print('NO ROM WRITTEN: requires compression capacity solution')
