from pathlib import Path
from PIL import Image
import sys,struct,json,hashlib
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress,compress_optimal
source=Path('assets/logo_5customs_source.png');im=Image.open(source).convert('RGBA');im=im.crop(im.getchannel('A').getbbox());im.thumbnail((40,32),Image.Resampling.LANCZOS)
canvas=Image.new('RGBA',(48,32));canvas.alpha_composite(im,((48-im.width)//2,(32-im.height)//2));rgb=Image.new('RGBA',canvas.size,(0,0,0,255));rgb.alpha_composite(canvas);rgb=rgb.convert('RGB')
base=Path('work/treasure_hunter_fr_alpha21_candidate.sfc').read_bytes();raw,_=decompress(base,0x2fbc55)
for colors in [7]:
 original=Image.open(source).convert('RGBA');original=original.crop(original.getchannel('A').getbbox());background=Image.new('RGBA',original.size,(0,0,0,255));background.alpha_composite(original);original_palette=background.convert('RGB').quantize(colors=colors,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE);pal=original_palette.getpalette();q=Image.new('P',rgb.size)
 candidates=[tuple(pal[i*3:i*3+3]) for i in range(colors)]
 for y in range(rgb.height):
  for x in range(rgb.width):
   color=rgb.getpixel((x,y));index=min(range(colors),key=lambda i:sum((color[c]-candidates[i][c])**2 for c in range(3)));q.putpixel((x,y),index)
 words=[0]
 for i in range(colors):
  a,b,c=pal[i*3:i*3+3];words.append(((a*31+127)//255)|(((b*31+127)//255)<<5)|(((c*31+127)//255)<<10))
 words+= [0]*(16-len(words));indices=[]
 for y in range(32):
  for x in range(48):indices.append(q.getpixel((x,y))+1 if canvas.getpixel((x,y))[3]>=128 else 0)
 sprites=[];data=bytearray(raw)
 for i in range(6):
  pixels=bytearray()
  for ty in range(2):
   for tx in range(2):
    tile=bytearray(32)
    for y in range(8):
     for x in range(8):
      px=i%3*16+tx*8+x;py=i//3*16+ty*8+y;z=indices[py*48+px]
      for bit in range(4):tile[(bit//2)*16+y*2+bit%2]|=((z>>bit)&1)<<(7-x)
    pixels.extend(tile);slot=i*2+tx+ty*16;data[0x1000+slot*32:0x1000+(slot+1)*32]=tile
  sprites.append(pixels.hex())
 packed=compress_optimal(data);print('colors',colors,'packed',len(packed),'original4611 capacity4796')
 preview=Image.new('RGBA',(48,32))
 for y in range(32):
  for x in range(48):
   z=indices[y*48+x];w=words[z];preview.putpixel((x,y),tuple(((w>>s)&31)*255//31 for s in (0,5,10))+(255 if z else 0,))
 preview.resize((384,256),Image.Resampling.NEAREST).save(f'work/logo_native_{colors}.png')
 asset={'enabled':True,'width':48,'height':32,'raster_size':[im.width,im.height],'source_name':source.name,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'sprite_data_hex':sprites,'palette_bgr555_hex':struct.pack('<16H',*words).hex()}
 Path(f'assets/title_logo_{colors}.json').write_text(json.dumps(asset,indent=2)+'\n',encoding='utf-8')
 if len(packed)<=4796:
  r=bytearray(base);r[0x2fbc55:0x2fbc55+len(packed)]=packed
  descriptor=b''.join(struct.pack('<BhhH',0,-16 if i<3 else 0,-24+(i%3)*16,0x3e00+i*2) for i in range(6))+b'\xff';r[0x286e5:0x28710]=descriptor
  body=0x2ff4c;cpu=0x85ff4c;code=bytearray.fromhex('08c23048daa20000bf0000009f5f097ee8e8e02000d0f1fa68285ceeb281');code[9:12]=(cpu+len(code)).to_bytes(3,'little');blob=code+struct.pack('<16H',*words);assert r[body:body+len(blob)]==b'\xff'*len(blob);r[body:body+len(blob)]=blob
  for hook in [0x28652,0x28660]:r[hook+1:hook+4]=cpu.to_bytes(3,'little')
  r[0x7fdc:0x7fe0]=b'\xff\xff\0\0';check=sum(r)&65535;struct.pack_into('<HH',r,0x7fdc,check^65535,check)
  Path(f'work/diagnostics/alpha21_logo_probe_{colors}.sfc').write_bytes(r)
