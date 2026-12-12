from pathlib import Path
import struct
v=Path('work/emulation/alpha21_main_menu_complete/snesVideoRam.bin').read_bytes()
for row in range(0,16):print(row,' '.join('%04X'%x for x in struct.unpack_from('<8H',v,0x8000+row*64)))
for base in [0xc000,0x6000]:
 p=v[base+32:base+96]
 print('base',hex(base),'nonzero',sum(bool(x) for x in p))
 for f in Path('work/emulation/alpha21_main_menu_complete').glob('decoded_*.bin'):
  a=f.read_bytes().find(p)
  if a>=0:print(f.name,hex(a))
