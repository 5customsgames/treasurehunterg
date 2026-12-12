from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes()
for off in range(0x10d60,0x10ea0,16):print(hex(off),r[off:off+16].hex(' '))
