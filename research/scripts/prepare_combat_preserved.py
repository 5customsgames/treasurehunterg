from pathlib import Path
import sys
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_codec import pc_to_cpu
r=bytearray(Path('work/treasure_hunter_fr_alpha18_candidate.sfc').read_bytes());at=0x3f1000
body=bytes.fromhex('a9008ff0fe7f a2ff b50048cae0ffd0f8 a21f bd c018 48cae0ffd0f7 a91f22e5c782 e230 a200 689dc018e8e020d0f7 a200 689500e8d0fa')
code=bytes.fromhex('08c23048da5a8be230f47e7eababaff0fe7f')+bytes([0xf0,len(body)])+body+bytes.fromhex('abc2307afa68288bf48484ababda5c11e384')
assert r[at:at+len(code)]==b'\xff'*len(code);r[at:at+len(code)]=code;r[0x2630d:0x26311]=b'\x5c'+pc_to_cpu(at).to_bytes(3,'little');Path('work/diagnostics/alpha18_combat_preserved.sfc').write_bytes(r)

