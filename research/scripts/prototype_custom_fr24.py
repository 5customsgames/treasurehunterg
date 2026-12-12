from pathlib import Path
import sys,struct,json
sys.path.insert(0,'outputs/treasure_hunter_fr');import thg_interface as u
from thg_lz import decompress,compress_optimal
r=Path('work/roms/en.sfc').read_bytes();b=bytearray(Path('work/treasure_hunter_fr_alpha23_candidate.sfc').read_bytes());f,_=decompress(b,u.FONT);f=bytearray(f);m,_=decompress(b,u.MAP);m=bytearray(m)
fields=[('VALIDER',(0x48,0x49,0x4a,0x4b)),('ATTAQUE',(0xae,0xaf,0x84,0x87)),('COURSE',(0x2e,0x2f,0x68)),('ANNULER',(0x69,0x6a,0x6b,0x6c)),('TERMINER',(0x8e,0x8f,0x8a,0xe0))]
for text,cols in fields:
 width,points=u.layout(text,True);assert width<=len(cols)*8,(text,width);u.paint(f,text,cols,True);print(text,width)
blanks=(0x4b,0x84,0x87,0x68,0x6c,0x8a,0xe0)
for off in range(0,len(m)-1,2):
 word=struct.unpack_from('<H',m,off)[0];t=(word&1023)-512
 if t in blanks or t-16 in blanks:struct.pack_into('<H',m,off,(word&~1023)|(0x264 if t in blanks else 0x274))
for addr,data,cap in [(u.FONT,f,u.FONT_CAPACITY),(u.MAP,m,u.MAP_CAPACITY)]:
 packed=compress_optimal(data);print(hex(addr),len(packed),cap);assert len(packed)<=cap;b[addr:addr+len(packed)]=packed
rows=['11656667111195969702696a6b6c00','1165666711119596970300','1165666711119fa08588696a6b6c00','1165666711115f6079117a7b7c7d00','8f908bb1ff'];stream=bytes.fromhex(''.join(rows))
assert b[0x1d800:0x1d800+len(stream)]==b'\xff'*len(stream)
assert b[0x15517:0x15526]==bytes.fromhex('a93f8dd718a9d48dd818a9838dd918')
b[0x1d800:0x1d800+len(stream)]=stream;b[0x15518]=0;b[0x1551d]=0xd8
Path('work/diagnostics/alpha24_custom_fr_probe.sfc').write_bytes(b)
Path('work/custom_prototype24.json').write_text(json.dumps(dict(fields=fields,blanks=blanks,stream_hex=stream.hex(),stream_pc=0x1d800,source_pc=0x1d43f,pointer_operands=[0x15518,0x1551d],limitations=['Diagnostic only; fixed free address must become shared allocation.','Other consumers of shared glyphs need further path coverage.']),ensure_ascii=False,indent=2),encoding='utf-8')
