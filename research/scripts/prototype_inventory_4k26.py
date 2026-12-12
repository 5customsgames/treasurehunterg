from pathlib import Path
import sys,struct,json
sys.path.insert(0,'outputs/treasure_hunter_fr');import thg_interface as u
from thg_lz import decompress,compress_optimal
b=bytearray(Path('work/treasure_hunter_fr_alpha24_candidate.sfc').read_bytes());f,_=decompress(b,u.FONT);f=bytearray(f);m,_=decompress(b,u.MAP);m=bytearray(m)
fields=[('RELÂCHER',(0x80,0x81,0x84,0x87)),('DONNER',(0x82,0x83,0x8a)),('LANCER',(0x88,0x89,0x6c)),('JETER',(0x85,0x86,0xe0))]
for text,cols in fields:u.paint(f,text,cols,True)
fpacked=compress_optimal(f);assert len(fpacked)<=u.FONT_CAPACITY;b[u.FONT:u.FONT+len(fpacked)]=fpacked
for offset,cols in [(0x170,fields[1][1]),(0x1e4,fields[2][1]),(0x1f0,fields[3][1])]:
 for y in (0,1):
  for i,tile in enumerate(cols):struct.pack_into('<H',m,offset+y*64+i*2,0x2200+tile+y*16)
mpacked=compress_optimal(m);assert len(mpacked)<=u.MAP_CAPACITY;b[u.MAP:u.MAP+len(mpacked)]=mpacked
slot=0x179b8;data=bytes.fromhex('81828588ff');assert b[slot:slot+len(data)]==b'\xff'*len(data);b[slot:slot+len(data)]=data
for off in range(0x16a63,0x16a95,2):
 if struct.unpack_from('<H',b,off)[0]==0xeab5:struct.pack_into('<H',b,off,0xf9b8)
b[0x16ac1:0x16ac5]=bytes.fromhex('8687b1ff')
Path('work/diagnostics/alpha26_inventory_4k_probe.sfc').write_bytes(b);Path('work/inventory_4k_probe26.json').write_text(json.dumps(dict(fields=fields,font_decoded=4096,font_compressed=len(fpacked),map_compressed=len(mpacked),limitations=['Diagnostic single active verb only.','Borrowed custom-settings glyphs require restore on inventory exit before production.','Start battle tests before battle font/map cache initialization, not from stale post-init state.']),ensure_ascii=False,indent=2),encoding='utf-8');print('Wrote4k probe; font',len(fpacked),'map',len(mpacked))
