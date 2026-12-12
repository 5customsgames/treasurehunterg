import sys,hashlib,struct
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
r=Path('work/roms/en.sfc').read_bytes();j=Path('work/roms/jp.sfc').read_bytes()
for off,nextoff in [(0x2f89be,0x2f941e),(0x2f9bb2,0x2fa1e3)]:
 a,n=decompress(r,off);b,m=decompress(j,off);print(hex(off),'EN',n,'JP',m,'next distance',nextoff-off,'JPend',hex(off+m),'ENtailSameJP',r[off+n:off+m]==j[off+n:off+m],'entireIntervalTailHash',hashlib.sha256(r[off+n:off+m]).hexdigest())
