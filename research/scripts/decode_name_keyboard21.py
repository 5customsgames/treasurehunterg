from pathlib import Path
import sys,struct
sys.path.insert(0,'outputs/treasure_hunter_fr');import thg_graphics as g
v=Path('work/emulation/alpha21_name_screen/decoded_C8B1DC_7FC000.bin').read_bytes();lookup={g.glyph(c,0x0200):c for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789?!'.,&-: "}
for row in range(8,63,3):
 words=struct.unpack_from('<32H',v,(row+1)*64)
 print(row,repr(''.join(lookup.get(x,' ' if x==0 else '?') for x in words)), ' '.join('%04X'%x for x in words[5:27]))
print('tail',v[4096:].hex())
