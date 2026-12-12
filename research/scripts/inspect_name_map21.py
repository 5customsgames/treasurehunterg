from pathlib import Path
import struct
v=Path('work/emulation/alpha21_name_screen/decoded_C8B1DC_7FC000.bin').read_bytes();print('map',len(v),v[:32].hex());font=Path('work/emulation/alpha21_name_screen/decoded_C8B0AE_7F8000.bin').read_bytes();print('font',len(font),font[:32].hex())
# Locate familiar large-font letter sequences in the native map.
p=struct.pack('<5H',*[0x22b1+i for i in range(5)]);print('ABCDE',hex(v.find(p)))
