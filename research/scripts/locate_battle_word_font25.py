import sys
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
v=Path('work/emulation/alpha25_first_battle/snesVideoRam.bin').read_bytes();r=Path('work/roms/en.sfc').read_bytes();f,_=decompress(r,0x2f89be);converted=bytes(x|(~f[i+1]&255) if i%2==0 else x for i,x in enumerate(f))
for addr in [0x200,0x800,0xc00,0x100]:
 print(hex(addr),'rawfind',hex(v.find(f[addr:addr+64])),'convfind',hex(v.find(converted[addr:addr+64])))
w=Path('work/emulation/alpha25_first_battle/snesWorkRam.bin').read_bytes();print('battle1800',w[0x1800:0x1808].hex(),'18c0',w[0x18c0:0x18c8].hex())
