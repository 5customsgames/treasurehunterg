from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes();seq=bytes.fromhex('2283eb84');i=0
while True:
 i=r.find(seq,i)
 if i<0:break
 print(hex(i),r[max(0,i-26):i+8].hex(' '));i+=1
