from pathlib import Path
r=Path('work/roms/jp.sfc').read_bytes()
for off in range(0x1d3e0,0x1d440,16):print(hex(off),r[off:off+16].hex(' '))
