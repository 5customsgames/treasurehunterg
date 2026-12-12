from pathlib import Path
from PIL import Image
for name in ['DFEB5E_7E2000','DFEFAE_7E2000','DF89BE_7E2000']:
 d=Path('work/emulation/alpha21_main_menu_complete/decoded_'+name+'.bin').read_bytes();tiles=len(d)//16;out=Image.new('RGB',(128,((tiles+15)//16)*8))
 for t in range(tiles):
  for y in range(8):
   for x in range(8):
    z=((d[t*16+y*2]>>(7-x))&1)|(((d[t*16+y*2+1]>>(7-x))&1)<<1)
    if z:out.putpixel((t%16*8+x,t//16*8+y),(z*85,)*3)
 out.resize((512,out.height*4)).save('work/ui_src_'+name+'.png')
