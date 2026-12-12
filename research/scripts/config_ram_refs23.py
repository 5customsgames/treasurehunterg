from pathlib import Path
w=Path('work/emulation/alpha23_config_audit/snesWorkRam.bin').read_bytes();r=Path('work/roms/en.sfc').read_bytes()
for seq in [bytes.fromhex('c022c122c222'),bytes.fromhex('c002c102c202')]:
 for name,data in [('WRAM',w),('ROM',r)]:
  hits=[];off=0
  while True:
   off=data.find(seq,off)
   if off<0:break
   hits.append(hex(off));off+=1
  print(name,seq.hex(),hits)
