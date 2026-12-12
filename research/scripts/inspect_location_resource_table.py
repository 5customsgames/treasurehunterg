from pathlib import Path
import struct
r=Path('work/roms/en.sfc').read_bytes();j=Path('work/roms/jp.sfc').read_bytes()
for word in [0xafd9,0xb63e]:
 p=struct.pack('<H',word);k=0x160000;hits=[]
 while True:
  a=r.find(p,k,0x168000)
  if a<0:break
  hits.append(hex(a));k=a+1
 print(hex(word),hits)
for off in [0x160000,0x160020,0x160040,0x160060]:print(hex(off),r[off:off+32].hex(),j[off:off+32].hex())
# FF runs in bank AC, candidates for an expanded compressed stream.
i=0x160000;runs=[]
while i<0x168000:
 if r[i]!=255:i+=1;continue
 end=i+1
 while end<0x168000 and r[end]==255:end+=1
 if end-i>=512:runs.append((hex(i),end-i))
 i=end
print('free',runs)
