from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes()
for off in range(0x16300,0x163d0,16):print(hex(off),r[off:off+16].hex(' '))
for off in range(0x16820,0x168d0,16):print(hex(off),r[off:off+16].hex(' '))
