from pathlib import Path
import subprocess,re
paths=subprocess.check_output(['git','ls-files','-z']).decode('utf-8').split('\0');paths=[p for p in paths if p]
for p in paths:
 assert not p.startswith(('work/','assets/'))
 assert Path(p).suffix.lower() not in ('.sfc','.smc','.rom','.srm','.sav','.state','.bin','.exe','.dll'),p
patterns=[re.compile(rb'ghp_[A-Za-z0-9]{30,}'),re.compile(rb'github_pat_[A-Za-z0-9_]{40,}'),re.compile(rb'sk-[A-Za-z0-9]{30,}')]
for p in paths:
 if Path(p).suffix.lower() in ('.py','.json','.txt','.md','.lua'):
  raw=Path(p).read_bytes()
  assert not any(pattern.search(raw) for pattern in patterns),'Potential credential detected in '+p
print('PASS staged inventory:',len(paths),'files; no ROM/save/emulator files or recognized token patterns')
