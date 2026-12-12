import sys,struct,json
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress,compress_optimal
r=Path('work/roms/en.sfc').read_bytes();v=Path('work/emulation/alpha21_main_menu_complete/snesVideoRam.bin').read_bytes();d,n=decompress(r,0x2f89be);converted=bytearray(d)
for i in range(0,len(d),2):converted[i]|=255^d[i+1]
print('font',len(d),n,'optimal',len(compress_optimal(d)),'converted match',sum(a!=b for a,b in zip(converted,v[0xe000:0xf000])))
results=[]
for index in range(16):
 ptr=struct.unpack_from('<H',r,0x2f8000+index*2)[0];pc=0x2f0000+ptr
 data,size=decompress(r,pc);hits=[]
 for off in range(0,len(data)-2,2):
  a,b=struct.unpack_from('<2H',data,off)
  if a&1023==0x22c and b&1023==0x22d:hits.append((hex(off),hex(a),hex(b)))
 if hits:results.append((index,hex(pc),len(data),hits))
print('Exitmaprefs',results)
f=Path('work/emulation/alpha21_main_menu_complete/decoded_DF9BB2_7EC000.bin').read_bytes()
for tile in [0x220,0x228,0x22c]:
 hits=[hex(i) for i in range(0,len(f)-1,2) if struct.unpack_from('<H',f,i)[0]&1023==tile];print(hex(tile),hits)
Path('work/main_ui_font_analysis21.json').write_text(json.dumps({'source_pc':0x2f89be,'source_compressed_bytes':n,'decoded_bytes':len(d),'optimal_original_bytes':len(compress_optimal(d)),'exit_map_refs':results},indent=2),encoding='utf-8')
