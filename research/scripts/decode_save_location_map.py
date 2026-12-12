import sys,struct,json
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_codec import GLYPHS
v=Path('work/emulation/alpha19_native_codec/decoded_ACB63E_7FA000.bin').read_bytes();rows=[]
for i in range(len(v)//32):
 words=struct.unpack_from('<16H',v,i*32);text=''.join(' ' if x==0x2000 else GLYPHS.get((x&1023)-0x4e,f'<{x:04X}>') for x in words);rows.append({'index':i,'lines':[text[:8].rstrip(),text[8:].rstrip()]});print(i,repr(text[:8]),repr(text[8:]))
print('tail',v[-1]);Path('work/save_location_tilemap_research.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
