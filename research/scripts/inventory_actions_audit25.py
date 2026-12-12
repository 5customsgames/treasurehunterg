from pathlib import Path
import sys,struct
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
r=Path('work/roms/en.sfc').read_bytes();v=Path('work/emulation/alpha25_inventory_actions_audit/snesVideoRam.bin').read_bytes();m,_=decompress(r,0x2f9bb2)
for row in range(4,11):
 words=struct.unpack_from('<32H',v,0x8000+row*64)
 print(row,' '.join(f'{i}:{w:04X}' for i,w in enumerate(words) if 0x200<=w&1023<=0x2ff))
for target in [0x280,0x282,0x285,0x288]:print(hex(target),[hex(i) for i in range(0,len(m)-1,2) if struct.unpack_from('<H',m,i)[0]&1023==target])
