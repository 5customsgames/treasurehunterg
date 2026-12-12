from pathlib import Path
r=Path('work/treasure_hunter_fr_alpha24_candidate.sfc').read_bytes()
for p in [0x3f0000,0x3f8000,0x3f8100]:print(hex(p),r[p:p+16].hex())
