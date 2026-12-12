from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes();j=Path('work/roms/jp.sfc').read_bytes();a=0x2f9bb2+1540;b=0x2fa1e3
print('EN',r[a:b].hex());print('JP',j[a:b].hex());print('samefirst5',r[a:a+5]==j[a:a+5])
