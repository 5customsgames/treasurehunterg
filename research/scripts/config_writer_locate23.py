from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes()
for start in [0x6bf0,0xec00,0x1ec00]:
 print(hex(start))
 for off in range(start,start+96,16):print(hex(off),r[off:off+16].hex(' '))
