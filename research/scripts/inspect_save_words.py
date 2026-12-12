import sys,struct
sys.path.insert(0,'work');from thg_lz import decompress
from pathlib import Path
v,n=decompress(Path('work/roms/en.sfc').read_bytes(),0x25ec28)
def tile(ch):
 if ch==' ':return 0x2200
 index=ord(ch)-65 if ch.isupper() else ord(ch)-97+26
 slot=index+1;return 0x22b0+(slot//16)*32+slot%16
for text in ['No Data','Now Saving','Choose a Spot']:
 p=struct.pack('<'+'H'*len(text),*[tile(c) for c in text]);print(text,hex(v.find(p)))
# Candidate runs of bottom-half glyphs.
lookup={tile(c):c for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz '}
for start in range(0,len(v)-1,2):
 if start>=2 and struct.unpack_from('<H',v,start-2)[0] in lookup:continue
 pos=start;s=''
 while pos+1<len(v) and struct.unpack_from('<H',v,pos)[0] in lookup:
  s+=lookup[struct.unpack_from('<H',v,pos)[0]];pos+=2
 if len(s.strip())>=3:print(hex(start),repr(s))
