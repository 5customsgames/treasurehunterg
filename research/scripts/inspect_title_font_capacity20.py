import sys,collections
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress,compress_optimal
r=Path('work/roms/en.sfc').read_bytes();v,n=decompress(r,0x2fbc55);print('title source',len(v),n,hex(0x2fbc55+n),'next',hex(0x2fcf11));print('optimal original',len(compress_optimal(v)))
colors=collections.Counter()
for row in [6,7]:
 for col in range(2,10):
  tile=row*16+col
  for y in range(8):
   for x in range(8):colors[sum(((v[0x1000+tile*32+(bit//2)*16+y*2+bit%2]>>(7-x))&1)<<bit for bit in range(4))]+=1
print('colors',dict(colors));runs=[];i=0x2f8000
while i<0x300000:
 if r[i]!=255:i+=1;continue
 end=i+1
 while end<0x300000 and r[end]==255:end+=1
 if end-i>=128:runs.append((hex(i),end-i))
 i=end
print('free',runs)
