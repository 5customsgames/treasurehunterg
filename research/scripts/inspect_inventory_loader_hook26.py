from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes()
for off in range(0x2dfa,0x2e31,16):print(hex(off),r[off:off+16].hex(' '))
for off in range(0x16680,0x16730,16):print(hex(off),r[off:off+16].hex(' '))
