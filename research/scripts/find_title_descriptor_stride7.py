from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes();hits=[]
for i in range(len(r)-28):
 if all(r[i+7*j]==0x62+j*2 for j in range(4)):hits.append((hex(i),r[i-7:i+31].hex()))
print(hits[:20],len(hits))
