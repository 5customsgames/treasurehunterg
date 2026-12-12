from pathlib import Path
import struct,json
v=Path('work/emulation/alpha23_config_audit/snesVideoRam.bin').read_bytes();r=Path('work/roms/en.sfc').read_bytes()
for row in range(4,16):
 words=struct.unpack_from('<32H',v,0x8000+row*64)
 print(hex(0x8000+row*64),' '.join(f'{i}:{w:04X}' for i,w in enumerate(words) if 0x240<=w&1023<=0x2ff))
for seq in [bytes.fromhex('c002c102c202'),bytes.fromhex('c022c122c222'),bytes.fromhex('c0c1c2'),bytes.fromhex('4445464748')]:
 hits=[];off=0
 while True:
  off=r.find(seq,off)
  if off<0:break
  hits.append(hex(off));off+=1
 print(seq.hex(),hits[:25])
