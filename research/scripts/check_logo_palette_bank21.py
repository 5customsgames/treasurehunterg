from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes();c=Path('work/emulation/alpha21_title_same_font/snesCgRam.bin').read_bytes()
for p in range(8):
 a=0x28325+p*32;b=c[(128+p*16)*2:(144+p*16)*2];print(p,hex(a),r[a:a+32]==b,b.hex())
print('credit guards',r[0x286e5:0x28710].hex())
