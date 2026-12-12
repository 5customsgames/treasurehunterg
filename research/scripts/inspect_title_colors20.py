from pathlib import Path
import struct
v=Path('work/emulation/alpha20_title_palette/snesCgRam.bin').read_bytes()
for i in [0,1,7,14,15]:
 z=struct.unpack_from('<H',v,(128+i)*2)[0];print(i,hex(z),tuple(((z>>shift)&31)*255//31 for shift in [0,5,10]))
