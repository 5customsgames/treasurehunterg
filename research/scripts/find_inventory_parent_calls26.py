from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes()
for seq in ['2213c282','20f681','22a7e482','2225d982','226b8482']:
 p=0x10000;print(seq)
 while True:
  p=r.find(bytes.fromhex(seq),p,0x18000)
  if p<0:break
  print(hex(p),r[p-14:p+18].hex(' '));p+=1
