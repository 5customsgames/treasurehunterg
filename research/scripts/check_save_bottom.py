import sys,struct
sys.path.insert(0,'work')
from thg_lz import decompress
from pathlib import Path
v,n=decompress(Path('work/roms/en.sfc').read_bytes(),0x25ec28)
top=list(struct.unpack_from('<13H',v,0x1c52));bottom=[x+16 if x!=0x2200 else x for x in top]
for name,words in [('bottom',bottom),('bottom3',bottom[:3]),('top3',top[:3])]:
 p=struct.pack('<'+'H'*len(words),*words);hits=[];start=0
 while True:
  k=v.find(p,start)
  if k<0:break
  hits.append(hex(k));start=k+1
 print(name,hits[:30],len(hits))
for off in range(0x1c00,len(v),64):print(hex(off),' '.join('%04X'%x for x in struct.unpack_from('<'+str(min(32,(len(v)-off)//2))+'H',v,off)))
