import sys,struct,json
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
r=Path('work/roms/jp.sfc').read_bytes();v,n=decompress(r,0x16363e);print('JP',len(v),n)
for i in range(min(32,len(v)//32)):
 words=struct.unpack_from('<16H',v,i*32);print(i,' '.join('%04X'%w for w in words))
Path('work/save_location_tilemap_jp.bin').write_bytes(v)
