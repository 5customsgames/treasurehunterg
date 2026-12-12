from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes();j=Path('work/roms/jp.sfc').read_bytes()
for off in range(0x16a95,0x16ac5,4):print(hex(off),r[off:off+4].hex(),j[off:off+4].hex())
