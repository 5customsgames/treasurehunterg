from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes()
for off in range(0x1d3c0,0x1d4c0,16):print(f'{off:06X}',r[off:off+16].hex(' '))
