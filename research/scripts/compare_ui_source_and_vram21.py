from pathlib import Path
v=Path('work/emulation/alpha21_main_menu_complete/snesVideoRam.bin').read_bytes();d=Path('work/emulation/alpha21_main_menu_complete/decoded_DF89BE_7E2000.bin').read_bytes();print('src',d[0x200:0x220].hex());print('VRAM',v[0xe200:0xe220].hex());print('differences',sum(x!=y for x,y in zip(d[:3072],v[0xe000:0xec00])))
p=v[0xe200:0xe220]
for shift in range(-32,33,2):
 a=0x200+shift
 score=sum((x^y).bit_count() for x,y in zip(p,d[a:a+32]))
 if score<50:print(shift,score)
