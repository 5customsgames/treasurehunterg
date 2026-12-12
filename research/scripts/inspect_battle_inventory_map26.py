from pathlib import Path
import sys,struct
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress,compress_optimal
r=Path('work/roms/en.sfc').read_bytes()
for off in [0x2f941e,0x2f9bb2]:
 d,n=decompress(r,off);print(hex(off),len(d),n,'optimal',len(compress_optimal(d)))
 for target in [0x282,0x288,0x285]:
  hits=[i for i in range(0,len(d)-5,2) if struct.unpack_from('<H',d,i)[0]&1023==target and struct.unpack_from('<H',d,i+2)[0]&1023==target+1]
  print(hex(target),[(hex(i),d[i:i+8].hex()) for i in hits])
