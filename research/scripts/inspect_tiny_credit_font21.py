import sys,collections
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
v,_=decompress(Path('work/roms/en.sfc').read_bytes(),0x2fbc55);grid=[];colors=collections.Counter()
for y in range(8):
 row=[]
 for x in range(96):
  t=x//8;a=0x1000+t*32;z=sum(((v[a+(b//2)*16+y*2+b%2]>>(7-x%8))&1)<<b for b in range(4));colors[z]+=1;row.append(z)
 grid.append(row)
print(colors)
for row in grid:print(''.join('#' if z else ' ' for z in row))
xs=[x for x in range(96) if any(grid[y][x] for y in range(8))];runs=[]
for x in xs:
 if not runs or x>runs[-1][-1]+1:runs.append([x])
 else:runs[-1].append(x)
for run in runs:print(run[0],run[-1],[''.join('1' if grid[y][x] else '0' for x in run) for y in range(8)])
