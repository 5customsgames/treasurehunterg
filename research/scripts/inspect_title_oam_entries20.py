from pathlib import Path
v=Path('work/emulation/alpha20_title_oam/snesSpriteRam.bin').read_bytes()
for i in range(128):
 x,y,t,attr=v[i*4:i*4+4];high=(v[512+i//4]>>((i%4)*2))&3
 if 90<=y<=145:print(i,x,y,hex(t),hex(attr),high)
