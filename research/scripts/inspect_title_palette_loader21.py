from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes()
for off in [0x2821d,0x28365,0x283a5]:print(hex(off),r[off:off+96].hex())
