from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes();i=0x28000;runs=[]
while i<0x30000:
 if r[i]!=255:i+=1;continue
 e=i+1
 while e<0x30000 and r[e]==255:e+=1
 if e-i>=43:runs.append((hex(i),e-i))
 i=e
print(runs)
