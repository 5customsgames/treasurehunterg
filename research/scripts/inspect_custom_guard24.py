import sys
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');import thg_interface as u
r=Path('work/roms/en.sfc').read_bytes()
print(len(u.CUSTOM_ORIGINAL),u.CUSTOM_END-u.CUSTOM_SOURCE)
print(r[u.CUSTOM_SOURCE:u.CUSTOM_END].hex());print(u.CUSTOM_ORIGINAL.hex());print(r[0x15517:0x15526].hex(),u.CUSTOM_SIGNATURE.hex())
