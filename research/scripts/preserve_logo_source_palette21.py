from pathlib import Path
p=Path('work/prepare_logo_probe21.py');s=p.read_text(encoding='utf-8');s=s.replace('for colors in [15,11,7]:','for colors in [7]:')
old="q=rgb.quantize(colors=colors,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE);pal=q.getpalette();words=[0]";assert old in s
new="""original=Image.open(source).convert('RGBA');original=original.crop(original.getchannel('A').getbbox());background=Image.new('RGBA',original.size,(0,0,0,255));background.alpha_composite(original);original_palette=background.convert('RGB').quantize(colors=colors,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE);pal=original_palette.getpalette();q=Image.new('P',rgb.size)
 candidates=[tuple(pal[i*3:i*3+3]) for i in range(colors)]
 for y in range(rgb.height):
  for x in range(rgb.width):
   color=rgb.getpixel((x,y));index=min(range(colors),key=lambda i:sum((color[c]-candidates[i][c])**2 for c in range(3)));q.putpixel((x,y),index)
 words=[0]"""
s=s.replace(old,new);p.write_text(s,encoding='utf-8')
