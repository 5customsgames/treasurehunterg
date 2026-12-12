from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes()
for o in range(0x2821d,0x28265):print(hex(o),hex(r[o]))
