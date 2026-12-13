from pathlib import Path
import sys,json,struct,hashlib
sys.path.insert(0,'outputs/treasure_hunter_fr')
from thg_lz import decompress,compress_optimal
source=Path('work/roms/en.sfc').read_bytes();rom=bytearray(Path('work/treasure_hunter_fr_alpha28_candidate.sfc').read_bytes());tiles,oldg=decompress(source,0x2ff02a);tilemap,oldm=decompress(source,0x2ff27a);tiles=bytearray(tiles);tilemap=bytearray(tilemap)
font=json.loads(Path('work/battle_banner_font29.json').read_text(encoding='utf-8'));text='COMBAT !';pixels={};pen=0
for ch in text:
 g=font['glyphs'][ch]
 for y,row in enumerate(g['rows']):
  for x,v in enumerate(row):
   if int(v):pixels[(pen+g['left']+x,g['top']+y)]=max(int(v),pixels.get((pen+g['left']+x,g['top']+y),0))
 pen+=g['advance']
left=min(x for x,y in pixels);width=max(x for x,y in pixels)+1-left;assert width<=96;shift=(96-width)//2-left;pixels={(x+shift,y):v for (x,y),v in pixels.items()};assert all(0<=x<96 and 0<=y<32 for x,y in pixels)
assigned={};extra=48;map_changes=[]
for ty in range(4):
 for tx in range(12):
  at=((ty+3)*32+tx+10)*2;word=struct.unpack_from('<H',tilemap,at)[0];tile=word&1023;data=bytearray(32)
  for y in range(8):
   for x in range(8):
    value=pixels.get((tx*8+x,ty*8+y),0)
    for plane in range(4):data[(plane//2)*16+y*2+plane%2]|=((value>>plane)&1)<<(7-x)
  data=bytes(data)
  if tile in assigned and assigned[tile]!=data:
   assert extra<72;new=extra;extra+=1;map_changes.append({'offset':at,'from':tile,'to':new});tile=new;struct.pack_into('<H',tilemap,at,(word&~1023)|tile)
  assigned[tile]=data;tiles[tile*32:(tile+1)*32]=data
# Store the48 visible cells in row order. This removes the old shared top-T
# reference without altering any pixel, and improves the256-byte LZ locality.
ordered=bytearray(tiles);ordered_map=bytearray(tilemap)
for i in range(48):
 ty,tx=divmod(i,12);at=((ty+3)*32+tx+10)*2;word=struct.unpack_from('<H',tilemap,at)[0];old_tile=word&1023
 ordered[(i+1)*32:(i+2)*32]=tiles[old_tile*32:(old_tile+1)*32]
 struct.pack_into('<H',ordered_map,at,(word&~1023)|(i+1))
tiles=ordered;tilemap=ordered_map
packed=compress_optimal(tiles);maps=compress_optimal(tilemap);capacity=oldg+oldm;assert len(packed)+len(maps)<=capacity,(len(packed),len(maps),capacity)
assert struct.unpack_from('<3H',source,0x2f801a)==(0xf02a,0xf27a,0xf2ec)
start=0x2ff02a;map_start=start+len(packed);rom[start:start+capacity]=packed+maps+b'\xff'*(capacity-len(packed)-len(maps));struct.pack_into('<H',rom,0x2f801c,(map_start&32767)|32768)
rom[0x7fdc:0x7fe0]=bytes.fromhex('ffff0000');cs=sum(rom)&65535;struct.pack_into('<HH',rom,0x7fdc,cs^65535,cs)
Path('work/diagnostics/alpha29_banner_probe.sfc').write_bytes(rom)
original_map,_=decompress(source,0x2ff27a)
map_changes=[{'offset':i,'from':struct.unpack_from('<H',original_map,i)[0],'to':struct.unpack_from('<H',tilemap,i)[0]} for i in range(0,len(tilemap),2) if original_map[i:i+2]!=tilemap[i:i+2]]
report={'sha256':hashlib.sha256(rom).hexdigest(),'text':text,'width':width,'graphics_compressed':len(packed),'map_compressed':len(maps),'combined_capacity':capacity,'map_pc':map_start,'map_changes':map_changes,'assigned_tiles':sorted(assigned),'limits':['Prototype only; font data not yet shipped in editor','Original96x32 geometry and palette retained; no source palette change']}
Path('work/battle_banner_probe29.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(report)
