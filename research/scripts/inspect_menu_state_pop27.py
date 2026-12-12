from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes()
for off in range(0x10000,0x10115,16):print(hex(off),r[off:off+16].hex(' '))
