from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
import json
font=ImageFont.truetype('C:/Windows/Fonts/ARIALNBI.TTF',112)
cap=font.getbbox('H');sx=0.20;sy=21/(cap[3]-cap[1]);glyphs={}
chars="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 !?.:-'ÉÈÊËÀÂÄÎÏÔÖÙÛÜÇŒ"
for ch in chars:
 box=font.getbbox(ch);advance=round(font.getlength(ch)*sx)
 if box[2]==box[0] or box[3]==box[1]:glyphs[ch]={'advance':advance,'left':0,'top':0,'rows':[]};continue
 im=Image.new('L',(box[2]-box[0],box[3]-box[1]));ImageDraw.Draw(im).text((-box[0],-box[1]),ch,font=font,fill=255)
 im=im.resize((max(1,round(im.width*sx)),max(1,round(im.height*sy))),Image.Resampling.LANCZOS).point(lambda v:min(3,(v+42)//85))
 rows=[''.join(str(im.getpixel((x,y))) for x in range(im.width)) for y in range(im.height)]
 # Shorten one repeated cedilla-stem row to retain its full curve in32 pixels.
 if ch=='Ç':
  assert rows[23]==rows[24];rows.pop(24)
  rows=rows[:21]+[rows[22],rows[24],rows[25]] # Three-row hook above actor sprites.
 glyphs[ch]={'advance':advance,'left':round(box[0]*sx),'top':6+round((box[1]-cap[1])*sy),'rows':rows}
result={'format':'thg-banner-2bit-font-1','height':32,'max_width':96,'style':'Condensed bold italic, 21-pixel capitals and native four-color palette','glyphs':glyphs}
Path('work/battle_banner_font29.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def render(text):
 pixels={};pen=0
 for ch in text:
  g=glyphs[ch]
  for y,row in enumerate(g['rows']):
   for x,v in enumerate(row):
    if int(v):pixels[(pen+g['left']+x,g['top']+y)]=max(int(v),pixels.get((pen+g['left']+x,g['top']+y),0))
  pen+=g['advance']
 left=min(x for x,y in pixels);right=max(x for x,y in pixels)+1;print(text,'width',right-left,'Y',min(y for x,y in pixels),max(y for x,y in pixels))
 im=Image.new('L',(96,32))
 for (x,y),v in pixels.items():
  x+=((96-(right-left))//2)-left
  if 0<=x<96 and 0<=y<32:im.putpixel((x,y),v*85)
 return im
canvas=Image.new('RGB',(384,32*4*3),'#202020')
for i,t in enumerate(['BATTLE!!','COMBAT !','ÉTAT !']):canvas.paste(render(t).resize((384,128)),(0,i*128))
canvas.save('work/battle_banner_font_preview29.png')
