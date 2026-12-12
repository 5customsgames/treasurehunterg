from pathlib import Path
from PIL import Image,ImageDraw
frames=[22200,22300,22400,22500,22700,22800,22900,23000]
for group in [1,2,3]:
 out=Image.new('RGB',(1024,520),'#223344');draw=ImageDraw.Draw(out)
 for i,n in enumerate(frames):
  path=Path(f'work/emulation/alpha07_magic{group}')/f'frame{n:05d}.png';im=Image.open(path);im.thumbnail((256,235));x=i%4*256;y=i//4*260;out.paste(im,(x,y+20));draw.text((x+3,y+3),f'magic{group} {n}',fill='white')
 out.save(f'work/alpha07_magic{group}_contact.png')
out=Image.new('RGB',(1280,520),'#223344');draw=ImageDraw.Draw(out)
for row,run in enumerate(['alpha07_skills_red','alpha07_skills_blue']):
 for col,n in enumerate(frames[:4]+[22700]):
  im=Image.open(Path('work/emulation')/run/f'frame{n:05d}.png');im.thumbnail((256,235));x=col*256;y=row*260;out.paste(im,(x,y+20));draw.text((x+3,y+3),run+' '+str(n),fill='white')
out.save('work/alpha07_technique_contact.png')
