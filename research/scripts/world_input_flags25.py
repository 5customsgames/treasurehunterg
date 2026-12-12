from pathlib import Path
for n in ['alpha19_cave_object','alpha25_natural_cave_up','alpha25_natural_cave_left','alpha25_cave_northeast','alpha25_cave_cross_left']:
 p=Path('work/emulation')/n/'snesWorkRam.bin'
 if p.exists():
  w=p.read_bytes();print(n,'1800',w[0x1800:0x1808].hex(),'18C0',w[0x18c0:0x18e0].hex(),'1A',w[0x1a30:0x1a34].hex())
