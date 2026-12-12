from pathlib import Path
v=Path('work/emulation/alpha21_name_screen/snesVideoRam.bin').read_bytes();p=v[0x2b1*32:0x2b2*32]
for f in Path('work/emulation/alpha21_name_screen').glob('decoded_*.bin'):
 d=f.read_bytes();a=d.find(p)
 if a>=0:print(f.name,hex(a))
