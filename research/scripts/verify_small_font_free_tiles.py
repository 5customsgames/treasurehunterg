import sys
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
v,n=decompress(Path('work/roms/en.sfc').read_bytes(),0x162fd9);print(len(v),n,all(x==0 for x in v[0x95*32:0xb8*32]))
