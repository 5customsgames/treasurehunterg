from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes()
for bank in range(128):
 p=bank*0x8000+0x6c1b
 if r[p:p+2] in [bytes.fromhex('973b'),bytes.fromhex('973e'),bytes.fromhex('993b'),bytes.fromhex('972f')]:print(hex(p),r[p-16:p+20].hex(' '))
