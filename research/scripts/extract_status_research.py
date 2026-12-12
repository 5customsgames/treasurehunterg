import sys,struct,json,hashlib
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_codec import Decoder,japanese_view
r=Path('work/roms/en.sfc').read_bytes();j=Path('work/roms/jp.sfc').read_bytes();d=Decoder(r);k=json.loads(Path('outputs/treasure_hunter_fr/jp_characters.json').read_text(encoding='utf-8'))['characters'];rows=[]
for i,a in enumerate(range(0x2f565,0x2f5e9,2)):
 ptr=struct.unpack_from('<H',r,a)[0];jp=struct.unpack_from('<H',j,a)[0];off=0x20000+ptr;jo=0x20000+jp;v=d.decode(off,200);jt,n=japanese_view(j,jo,k,200)
 assert 0xf500<=jp<0xfc00 and 0xf5e9<=ptr<0xfc00
 assert not v['opaque'] and v['terminator']==255
 rows.append({'index':i,'pointer_offset':a,'offset':off,'length':v['length'],'english':v['text'],'raw_hex':r[off:off+v['length']].hex(),'japanese_offset':jo,'japanese':jt,'jp_raw_hex':j[jo:jo+n].hex(),'controls':v['controls'],'build_support':'research_only','note':'Pointer table structure verified; consumer and actual display constraints still unresolved.'})
report={'source_sha256':hashlib.sha256(r).hexdigest(),'japanese_sha256':hashlib.sha256(j).hexdigest(),'table_offset':0x2f565,'count':len(rows),'evidence':'66 consecutive little-endian 16-bit pointers, same fixed bank85 in EN/JP; every EN target decodes without opaque bytes through FF. Not an event dialogue table. Consumer not yet proven.','entries':rows}
Path('work/status_messages_research_alpha17.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(len(rows),'messages inventoried');print(rows[1]['japanese']);print(rows[-1]['english'])

