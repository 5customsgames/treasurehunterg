from pathlib import Path
import sys,struct
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
r=Path('work/treasure_hunter_fr_alpha24_candidate.sfc').read_bytes();v=Path('work/emulation/alpha25_first_battle/snesVideoRam.bin').read_bytes();needle=v[0xe200:0xe240]
for i in range(16):
 ptr=struct.unpack_from('<H',r,0x2f8000+i*2)[0];off=0x2f0000+ptr;d,n=decompress(r,off);c=bytes(x|(~d[k+1]&255) if k%2==0 and k+1<len(d) else x for k,x in enumerate(d))
 if needle in d or needle in c:print(i,hex(off),len(d),'raw',hex(d.find(needle)),'converted',hex(c.find(needle)))
for p in Path('work/emulation/alpha25_first_battle').glob('decoded_*.bin'):
 d=p.read_bytes();c=bytes(x|(~d[k+1]&255) if k%2==0 and k+1<len(d) else x for k,x in enumerate(d))
 if needle in d or needle in c:print(p.name,'raw',hex(d.find(needle)),'converted',hex(c.find(needle)))
