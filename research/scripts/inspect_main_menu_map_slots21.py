import sys,struct
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
r=Path('work/roms/en.sfc').read_bytes();v,n=decompress(r,0x2f9bb2)
for off in [0x144,0x184,0x444,0x484,0x4c4,0x504,0x544,0x584,0x5c4,0x604]:print(hex(off),' '.join('%04X'%x for x in struct.unpack_from('<8H',v,off)))
# Verify the blank glyph pairs to be reused, without touching neighboring labels.
f,_=decompress(r,0x2f89be)
for tile in [0x22,0x32,0x2b,0x3b]:print('blank',hex(tile),f[tile*16:(tile+1)*16].hex())
print('map',n,'end',hex(0x2f9bb2+n))
