from pathlib import Path
import sys
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
r=Path('work/treasure_hunter_fr_alpha24_candidate.sfc').read_bytes();d,_=decompress(r,0x2f89be);n=Path('work/emulation/alpha25_first_battle/decoded_DF89BE_7E3000.bin').read_bytes();print('native decoded source diff',sum(a!=b for a,b in zip(d,n)),len(d),len(n));print('files native',n[0x200:0x220].hex(),'built',d[0x200:0x220].hex())
old=Path('work/roms/en.sfc').read_bytes();e,_=decompress(old,0x2f89be);print('native original EN diff',sum(a!=b for a,b in zip(e,n)))
