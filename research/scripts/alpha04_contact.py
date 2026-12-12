from pathlib import Path
from PIL import Image,ImageDraw
pairs=[('alpha04_final_opening',3100),('alpha04_final_opening',3600),('alpha04_final_opening',9000),('alpha04_final_opening',16000),('alpha04_real_menu',22300),('alpha04_menu_dynamic',3100),('alpha04_battle_ten',3100)]
out=Image.new('RGB',(768,780),'#223344');draw=ImageDraw.Draw(out)
for i,(run,n) in enumerate(pairs):
 im=Image.open(Path('work/emulation')/run/f'frame{n:05d}.png');im.thumbnail((256,235));x=i%3*256;y=i//3*260;out.paste(im,(x,y+20));draw.text((x+3,y+3),run+' '+str(n),fill='white')
out.save('work/alpha04_contact.png')
