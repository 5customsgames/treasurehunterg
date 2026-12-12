from pathlib import Path
from PIL import Image
im=Image.open(r'G:\Mon Drive\5customs\logo.png');print(im.mode,im.size,im.getextrema());r=Path('work/roms/en.sfc').read_bytes();hits=[]
for i in range(len(r)-40):
 if all(r[i+j*7]==j*2 and r[i+j*7+1]==0x30 for j in range(6)):hits.append((hex(i),r[i-5:i+44].hex()))
print(hits[:12],len(hits))
