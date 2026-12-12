from pathlib import Path
from PIL import Image,ImageDraw
pairs=[('alpha09_fruits_final',22200),('alpha09_fruits_final',22300),('alpha09_fruits_final',22400),('alpha09_fruits_final',22500),('alpha09_fruits_final',22700),('alpha09_fruits_final',22800),('alpha09_fruits_final',22900),('alpha09_fruits_final',23000),('alpha09_fruits_final',23100),('alpha09_widths_final',22200),('alpha09_widths_final',22300),('alpha09_widths_final',22400),('alpha09_widths_final',22500)]
out=Image.new('RGB',(1024,1040),'#223344');draw=ImageDraw.Draw(out)
for i,(run,n) in enumerate(pairs):
 im=Image.open(Path('work/emulation')/run/f'frame{n:05d}.png');im.thumbnail((256,235));x=i%4*256;y=i//4*260;out.paste(im,(x,y+20));draw.text((x+3,y+3),run+' '+str(n),fill='white')
out.save('work/alpha09_names_final_contact.png')
