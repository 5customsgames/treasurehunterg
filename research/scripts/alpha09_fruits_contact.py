from pathlib import Path
from PIL import Image,ImageDraw
frames=[22200,22300,22400,22500,22700,22800,22900,23000,23100]
out=Image.new('RGB',(768,780),'#223344');draw=ImageDraw.Draw(out)
for i,n in enumerate(frames):
 im=Image.open(Path('work/emulation/alpha09_fruits')/f'frame{n:05d}.png');im.thumbnail((256,235));x=i%3*256;y=i//3*260;out.paste(im,(x,y+20));draw.text((x+3,y+3),str(n),fill='white')
out.save('work/alpha09_fruits_contact.png')
