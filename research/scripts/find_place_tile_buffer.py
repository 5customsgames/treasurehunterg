from pathlib import Path
v=Path('work/emulation/alpha19_save_ram_dump/snesWorkRam.bin').read_bytes()
for p in [bytes.fromhex('602080207e207d20'),bytes.fromhex('60807e7d'),bytes.fromhex('602080207e207d200020002000200020'),bytes.fromhex('62207a208f207e20')]:
 hits=[];k=0
 while True:
  a=v.find(p,k)
  if a<0:break
  hits.append(hex(a));k=a+1
 print(p.hex(),hits[:25])
