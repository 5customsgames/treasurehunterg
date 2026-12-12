from pathlib import Path
import struct
v=Path('work/emulation/alpha23_config_audit/snesVideoRam.bin').read_bytes();r=Path('work/roms/en.sfc').read_bytes()
for tile in [0x2c0,0x2c1,0x2c2,0x2ce,0x244,0x2ec,0x2a5]:
 hits=[i for i in range(0,len(v)-1,2) if struct.unpack_from('<H',v,i)[0]&1023==tile]
 print(hex(tile),[hex(i) for i in hits][:35])
for addr in [0xc0,0xc1]:pass
