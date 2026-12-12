from pathlib import Path
import struct,collections
from PIL import Image
im=Image.open('work/emulation/alpha21_name_screen/frame02400.png').convert('RGB');print('size',im.size)
ys=[]
for y in range(90,im.height):
 c=sum(1 for x in range(48,208) if min(im.getpixel((x,y)))>170)
 if c>=8:ys.append(y)
print('text rows',ys)
v=Path('work/emulation/alpha21_name_screen/decoded_C8B1DC_7FC000.bin').read_bytes();counts=collections.Counter(struct.unpack_from('<'+str(len(v)//2)+'H',v));print(counts.most_common(15))
for base in [0x02b1,0x22b1,0x02a1,0x22a1]:
 p=struct.pack('<H',base);print(hex(base),[hex(i) for i in range(0,len(v)-1,2) if v[i:i+2]==p][:15])
