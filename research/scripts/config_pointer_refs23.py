from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes()
for ptr in [0xd3f5,0xd407,0xd419,0xd42c,0xd43f,0xd44d,0xd459,0xd467]:
 seq=ptr.to_bytes(2,'little');hits=[];i=0
 while True:
  i=r.find(seq,i)
  if i<0:break
  hits.append(hex(i));i+=1
 print(hex(ptr),hits[:30])
for off in range(0x1d3f5,0x1d43c):
 if r[off] in (0,255):print('boundary',hex(off),r[off])
