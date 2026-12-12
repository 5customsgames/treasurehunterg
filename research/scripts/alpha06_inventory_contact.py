from pathlib import Path
from PIL import Image,ImageDraw
pairs=[('alpha06_inventory_scan',22400),('alpha06_inventory_scan',22500),('alpha06_inventory_scan',22600),('alpha06_inventory_scan',22700),('alpha06_inventory_scan',22800),('alpha06_inventory_scan',22900),('alpha06_inventory_scan',23000),('alpha06_inventory_scan',23100),('alpha06_inventory_action',22500)]
out=Image.new('RGB',(768,780),'#223344');draw=ImageDraw.Draw(out)
for i,(run,n) in enumerate(pairs):
 im=Image.open(Path('work/emulation')/run/f'frame{n:05d}.png');im.thumbnail((256,235));x=i%3*256;y=i//3*260;out.paste(im,(x,y+20));draw.text((x+3,y+3),run+' '+str(n),fill='white')
out.save('work/alpha06_inventory_contact.png')
