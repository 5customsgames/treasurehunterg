from pathlib import Path
v=Path('work/emulation/alpha20_title_extended/snesSpriteRam.bin').read_bytes()
print([(v[i*4],v[i*4+1],hex(v[i*4+2])) for i in range(128) if v[i*4+1]==120][:24])
