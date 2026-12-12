from pathlib import Path
import struct
from thg_lz import decompress,compress_optimal as compress
r=bytearray(Path('work/treasure_hunter_fr_alpha19_candidate.sfc').read_bytes());raw,n=decompress(r,0x25ec28);raw=bytearray(raw);text='Choisir case'.ljust(13)
def tile(ch):
 if ch==' ':return 0x2200
 index=ord(ch)-ord('A') if ch.isupper() else ord(ch)-ord('a')+26
 slot=index+1;return 0x2200+0xb0+(slot//16)*32+slot%16
for base in (0x1bd2,0x1c52):
 for i,ch in enumerate(text):
  word=tile(ch);struct.pack_into('<H',raw,base+i*2,word)
  struct.pack_into('<H',raw,base-0x40+i*2,word-0x10 if ch!=' ' else word)
packed=compress(raw);assert len(packed)<=n,(len(packed),n);r[0x25ec28:0x25ec28+n]=packed+b'\x00'*(n-len(packed));assert decompress(r,0x25ec28)[0]==raw;Path('work/diagnostics/alpha19_save_header_fr.sfc').write_bytes(r);print(len(packed),n)
