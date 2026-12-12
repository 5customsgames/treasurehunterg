from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes()
for seq in [bytes.fromhex('f5d383'),bytes.fromhex('a9f58556'),bytes.fromhex('a9d38557'),bytes.fromhex('a9f5'),bytes.fromhex('a9d3')]:
 hits=[];off=0
 while True:
  off=r.find(seq,off)
  if off<0:break
  if len(seq)>2 or off<0x30000:hits.append(hex(off))
  off+=1
 print(seq.hex(),hits[:25])
