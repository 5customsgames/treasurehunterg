import sys,struct
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');import thg_graphics as g
v,_=g.decompress(Path('work/roms/en.sfc').read_bytes(),g.RESOURCE)
for field in g.FIELDS:
 for (base,width),line in zip(g.positions(field),field[4].split('\n')):
  for i,ch in enumerate(line.ljust(width)):
   word=g.glyph(ch,field[3]);actual=struct.unpack_from('<H',v,base+i*2)[0]
   if actual!=word:print(field[0],hex(base+i*2),repr(ch),hex(word),hex(actual))
for base in [0x1880,0x1900]:print([(hex(base+i*2),hex(struct.unpack_from('<H',v,base+i*2)[0])) for i in range(16)])
