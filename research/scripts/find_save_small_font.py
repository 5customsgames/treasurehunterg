from pathlib import Path
v=Path('work/emulation/alpha19_save_dump/snesVideoRam.bin').read_bytes();p=v[0x60*32:0x61*32]
for f in Path('work/emulation/alpha19_native_codec').glob('decoded_*.bin'):
 d=f.read_bytes();k=d.find(p)
 if k>=0:print(f.name,hex(k))
