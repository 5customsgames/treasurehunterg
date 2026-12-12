from pathlib import Path
v=Path('work/emulation/alpha21_main_menu_complete/snesVideoRam.bin').read_bytes();w=Path('work/emulation/alpha21_main_menu_complete/snesWorkRam.bin').read_bytes()
for off in [0xe200,0xe230,0xe280,0xe2c0]:print(hex(off),hex(w.find(v[off:off+32])))
