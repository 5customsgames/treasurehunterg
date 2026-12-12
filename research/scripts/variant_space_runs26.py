from pathlib import Path
r=Path('work/treasure_hunter_fr_alpha24_candidate.sfc').read_bytes();runs=[];start=None
for i in range(0x3f8000,0x400000):
 if r[i]==255:
  if start is None:start=i
 elif start is not None:
  if i-start>=200:runs.append((hex(start),i-start))
  start=None
if start is not None:runs.append((hex(start),len(r)-start))
print(runs)
