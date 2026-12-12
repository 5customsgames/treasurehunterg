from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes()
for off in range(0x155a0,0x156c0,16):print(hex(off),r[off:off+16].hex(' '))
