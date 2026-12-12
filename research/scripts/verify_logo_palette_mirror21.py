from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes();w=Path('work/emulation/alpha21_title_same_font/snesWorkRam.bin').read_bytes();c=Path('work/emulation/alpha21_title_same_font/snesCgRam.bin').read_bytes();print('palette mirror',w[0x77f:0x97f]==c,'palette0',w[0x87f:0x89f]==c[256:288])
p=bytes.fromhex('e586');hits=[];k=0
while True:
 a=r.find(p,k,0x30000)
 if a<0:break
 if 0x28000<=a:hits.append((hex(a),r[a-6:a+6].hex()))
 k=a+1
print(hits[:12])
