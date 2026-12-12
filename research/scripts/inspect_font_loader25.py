from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes()
for off in range(0x2e20,0x2e60,16):print(hex(off),r[off:off+16].hex(' '))
for off in [0x10452,0x109c9,0x52,0x20e0]:print(hex(off),r[off-16:off+32].hex(' '))
