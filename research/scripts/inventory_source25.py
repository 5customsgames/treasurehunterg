from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes();j=Path('work/roms/jp.sfc').read_bytes()
for off in range(0x16960,0x16b20,16):print(hex(off),r[off:off+16].hex(' '))
for off in [0x16abd,0x16ac1,0x16a63,0x1eabd]:print(hex(off),'EN',r[off:off+32].hex(' '),'JP',j[off:off+32].hex(' '))
