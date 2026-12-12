from pathlib import Path
import struct,sys
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
r=Path('work/roms/en.sfc').read_bytes();v=Path('work/emulation/alpha23_custom_integrated/snesVideoRam.bin').read_bytes();f,_=decompress(r,0x2f89be)
print('blank top tiles',[hex(t) for t in range(256) if t%32<16 and not any(f[t*16:(t+1)*16]+f[(t+16)*16:(t+17)*16])])
for row in range(7,18):
 words=struct.unpack_from('<32H',v,0x8000+row*64)
 print(hex(0x8000+row*64),' '.join(f'{i}:{w:04X}' for i,w in enumerate(words) if 0x200<=w&1023<=0x2ff))
for off in range(0x154e0,0x155d8,16):print(hex(off),r[off:off+16].hex(' '))
for off in range(0x156a0,0x15710,16):print(hex(off),r[off:off+16].hex(' '))
