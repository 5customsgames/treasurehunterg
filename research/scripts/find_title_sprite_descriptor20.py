from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes();w=Path('work/emulation/alpha20_title_oam/snesWorkRam.bin').read_bytes();o=Path('work/emulation/alpha20_title_oam/snesSpriteRam.bin').read_bytes()
p=o[24:40];print('oam',p.hex(),'wram',hex(w.find(p)),'rom',hex(r.find(p)))
hits=[]
for stride in (4,5,6,8):
 for i in range(len(r)-stride*3):
  if all(r[i+stride*j]==0x62+j*2 and r[i+stride*j+1]==0x30 for j in range(4)):
   hits.append((hex(i),stride,r[max(0,i-12):i+stride*4+10].hex()))
print(hits[:20],len(hits))
