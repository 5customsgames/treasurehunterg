from pathlib import Path
r=Path('work/treasure_hunter_fr_alpha22_candidate.sfc').read_bytes();best=[];start=None
for i in range(0x18000,0x20000):
 if r[i]==255:
  if start is None:start=i
 elif start is not None:
  if i-start>=100:best.append((hex(start),i-start))
  start=None
print(best[-10:])
