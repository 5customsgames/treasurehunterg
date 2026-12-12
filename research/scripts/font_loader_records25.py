from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes()
for off in range(0x1040b,0x10540,16):print(hex(off),r[off:off+16].hex(' '))
for off in range(0x35b0,0x3600,16):print(hex(off),r[off:off+16].hex(' '))
