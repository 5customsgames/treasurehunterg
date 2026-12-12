from pathlib import Path
v=Path('work/emulation/alpha21_main_menu_complete/snesVideoRam.bin').read_bytes();p=v[0xe200:0xe220]
for f in Path('work/emulation/alpha21_main_menu_complete').glob('decoded_*.bin'):
 d=f.read_bytes()
 for mode in ['invert','swap','invert_even','invert_odd']:
  q=bytes((p[i]^255) if mode=='invert' or mode=='invert_even' and i%2==0 or mode=='invert_odd' and i%2 else p[i^1] if mode=='swap' else p[i] for i in range(len(p)))
  k=d.find(q)
  if k>=0:print(f.name,mode,hex(k))
print('native',p.hex());d=Path('work/emulation/alpha21_main_menu_complete/decoded_DFEB5E_7E2000.bin').read_bytes();print('src',d[0x200:0x220].hex())
