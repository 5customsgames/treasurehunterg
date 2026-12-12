from pathlib import Path
v=Path('work/emulation/alpha21_main_menu_complete/snesVideoRam.bin').read_bytes()
for off in [0xe200,0xe230,0xe280,0xe2c0]:
 p=v[off:off+32];print(hex(off),sum(bool(x) for x in p))
 for f in Path('work/emulation/alpha21_main_menu_complete').glob('decoded_*.bin'):
  a=f.read_bytes().find(p)
  if a>=0:print(f.name,hex(a))
