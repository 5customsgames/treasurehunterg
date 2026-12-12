from pathlib import Path
import struct
v=Path('work/emulation/alpha20_title_tiles/snesVideoRam.bin').read_bytes()
for row in range(12,21):print(row,' '.join('%04X'%x for x in struct.unpack_from('<32H',v,0xe800+row*64)))
