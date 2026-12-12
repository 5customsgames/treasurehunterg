from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes()
for off in range(0x12b94,0x12c80,16):print(hex(off),r[off:off+16].hex(' '))
import json
f=bytes.fromhex(json.loads(Path('work/inventory_extended_font25.json').read_text(encoding='utf-8'))['font_hex']);w=Path('work/emulation/alpha25_font_buffer_trace/font_work_buffer.bin').read_bytes();converted=bytes(x|(~f[i+1]&255) if i%2==0 else x for i,x in enumerate(f))
for base in [0,0x1000,0x2000,0x3000]:print('buffer',hex(base),'diffrawfirst',sum(a!=b for a,b in zip(w[base:base+4096],f[:4096])),'diffconvfirst',sum(a!=b for a,b in zip(w[base:base+4096],converted[:4096])),'diffconvext',sum(a!=b for a,b in zip(w[base:base+4096],converted[4096:])))
