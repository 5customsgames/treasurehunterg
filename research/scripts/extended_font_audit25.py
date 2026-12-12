from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes()
for off in range(0x26b83,0x26bf8,16):print(hex(off),r[off:off+16].hex(' '))
v=Path('work/emulation/alpha25_inventory_actions_audit/snesVideoRam.bin').read_bytes();print('F000 nonzero',sum(bool(x) for x in v[0xf000:]),'C000..D000',sum(bool(x) for x in v[0xc000:0xd000]))
