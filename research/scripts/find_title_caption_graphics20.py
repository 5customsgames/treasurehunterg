from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes();v=Path('work/emulation/alpha20_title_oam/snesVideoRam.bin').read_bytes()
for off in [0x8040,0x8200,0x8c00,0x8c40,0x8e40]:
 p=v[off:off+64];print(hex(off),'nonzero',sum(bool(x) for x in p),'ROM',hex(r.find(p)))
 for f in Path('work/emulation/alpha20_title_oam').glob('decoded_*.bin'):
  a=f.read_bytes().find(p)
  if a>=0:print(f.name,hex(a))
