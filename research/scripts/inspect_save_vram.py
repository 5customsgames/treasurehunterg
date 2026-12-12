from pathlib import Path
import struct
v=Path('work/emulation/alpha19_save_dump/snesVideoRam.bin').read_bytes()
for row in range(32):
 words=struct.unpack_from('<32H',v,0xf000+row*64)
 print('%02d'%row,' '.join('%04X'%x for x in words[10:24]))
