from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes()
for off in range(0x14bdc0,0x14bf50,16):print(f'{off:06X}',r[off:off+16].hex(' '))
