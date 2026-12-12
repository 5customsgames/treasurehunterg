from PIL import Image,ImageDraw
from pathlib import Path
paths=[Path('work/emulation/alpha03_final_opening')/f'frame{n:05d}.png' for n in [3100,3600,9000,15000,16000]]+[Path('work/emulation/alpha03_ability/frame03100.png')]
out=Image.new('RGB',(768,520),'#223344');draw=ImageDraw.Draw(out)
for i,path in enumerate(paths):
 im=Image.open(path).convert('RGB');im.thumbnail((256,235));x=(i%3)*256;y=(i//3)*260
 out.paste(im,(x,y+20));draw.text((x+3,y+3),path.parent.name+' '+path.stem,fill='white')
out.save('work/alpha03_contact.png')
