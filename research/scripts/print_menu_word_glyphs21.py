from pathlib import Path
v=Path('work/emulation/alpha21_main_menu_complete/decoded_DF89BE_7E2000.bin').read_bytes()
for name,start,width in [('ITEM',0x20,16),('TECHNIQUE',0x23,32),('CONFIG',0x28,24),('EXIT',0x2c,16)]:
 print(name)
 for y in range(16):
  row=''
  for x in range(width):
   t=start+x//8+(y//8)*16;a=t*16+(y%8)*2;z=((v[a]>>(7-x%8))&1)|(((v[a+1]>>(7-x%8))&1)<<1);row+='#' if z==3 else ' '
  print(row)
