from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes();p=bytes.fromhex('bd5e06');k=0;hits=[]
while True:
 a=r.find(p,k)
 if a<0:break
 hits.append(hex(a));k=a+1
print(hits)
