from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes();p=0x10000
while True:
 p=r.find(bytes.fromhex('2229c282'),p,0x18000)
 if p<0:break
 print(hex(p),r[p-18:p+16].hex(' '));p+=1
