from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes();v=Path('work/emulation/alpha21_main_menu_complete/snesVideoRam.bin').read_bytes()
for off in [0xe200,0xe230,0xe280,0xe2c0]:
 print(hex(off),[(n,hex(r.find(v[off:off+n]))) for n in [8,16,32]])
