import json
from pathlib import Path
f=bytes.fromhex(json.loads(Path('work/inventory_extended_font25.json').read_text(encoding='utf-8'))['font_hex']);v=Path('work/emulation/alpha25_extended_font_probe/snesVideoRam.bin').read_bytes();expected=bytes(x|(~f[i+1]&255) if i%2==0 else x for i,x in enumerate(f))
print('first page diff',sum(a!=b for a,b in zip(v[0xe000:0xf000],expected[:4096])),'extra page diff',sum(a!=b for a,b in zip(v[0xf000:],expected[4096:])))
