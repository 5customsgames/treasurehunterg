from pathlib import Path
import sys,json,hashlib,struct,copy
sys.path.insert(0,str(Path('outputs/treasure_hunter_fr').resolve()));import thg_interface as u
from thg_lz import decompress
r=Path('work/roms/en.sfc').read_bytes();b=Path('work/treasure_hunter_fr_alpha24_candidate.sfc').read_bytes();p=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'));rows=[x for x in p['assets'] if x['family']=='interface_graphics'];checks=[]
def check(x,name):
 assert x,name
 checks.append(name);print('PASS',name)
f,m=u.source_resources(r);nf,fn=decompress(b,u.FONT);nm,mn=decompress(b,u.MAP)
body=0x10000+(b[u.CONFIG_OPERANDS[0]]|b[u.CONFIG_OPERANDS[1]]<<8);stream=u.config_stream(r,rows)
check(b[body:body+len(stream)]==stream and r[body:body+len(stream)]==b'\xff'*len(stream),'Configuration stream lives in a verified unused bank83 allocation')
check(b[u.CONFIG_SOURCE:u.CONFIG_END]==r[u.CONFIG_SOURCE:u.CONFIG_END],'Original configuration source preserved')
check(all(b[i]==r[i] for i in range(0x155d8,0x155f5) if i not in u.CONFIG_OPERANDS),'Only low/high pointer operands change; all setup instructions and bank remain intact')
check(b[0x1562e:0x15672]==r[0x1562e:0x15672],'Selection rectangles, columns and state-handling routine preserved')
check(stream.count(bytes.fromhex('9192939400'))==2 and stream.count(bytes.fromhex('a1a2a370'))==2,'Both cursor rows use complete four-cell labels')
check(stream.endswith(bytes.fromhex('71727374ff')) and stream.count(0)==3,'Four settings rows retain their native separators and terminator')
check(u.config_stream(r,[]) is None,'No configuration selection produces no stream or hook')
check(u.config_stream(r,[dict(id='U007.message',french='DÉBUT')])==u.CONFIG_ORIGINAL,'Editing an unrelated option preserves original cursor glyph references')
try:u.config_stream(bytes(bytearray(r[:u.CONFIG_SOURCE])+b'\x00'+r[u.CONFIG_SOURCE+1:]),rows)
except ValueError:check(True,'Configuration source tampering is rejected')
else:raise AssertionError('source guard')
for addr,data in u.build(r,rows):
 cap=u.FONT_CAPACITY if addr==u.FONT else u.MAP_CAPACITY
 check(len(data)<=cap and b[addr:addr+len(data)]==data,'Resource stays inside native allocation '+hex(addr))
 check(b[addr+len(data):addr+cap+32]==r[addr+len(data):addr+cap+32],'Resource tail and next stream unchanged '+hex(addr))
allowed_font={tile*16+i for _,_,_,cols,_,_ in u.FIELDS for c in cols for tile in (c,c+16) for i in range(16)}
check(all(x==y or i in allowed_font for i,(x,y) in enumerate(zip(f,nf))),'Unrelated glyphs, icons and alphabet tail unchanged')
for off in range(0,len(m)-1,2):
 old=struct.unpack_from('<H',m,off)[0]
 if old&1023 in (0x24f,0x25f):
  new=struct.unpack_from('<H',nm,off)[0];check(new&1023==(0x264 if old&1023==0x24f else 0x274),'Old blank reference retains blank pixels '+hex(off))
for name in ['alpha24_config_integrated','alpha24_custom_integrated','alpha24_toggle_integrated']:
 d=Path('work/emulation')/name;manifest=json.loads((d/'run_manifest.json').read_text());v=(d/'snesVideoRam.bin').read_bytes()
 check(manifest['exit_code']==0 and manifest['completed_frames']=='25220' and manifest['rom_sha256']==hashlib.sha256(b).hexdigest(),'Native completed current ROM '+name)
 check((d/'decoded_DF89BE_7E2000.bin').read_bytes()==nf,'Native decompressor returns exact French font '+name)
 expected=bytes(x | (~nf[i+1]&255) if i%2==0 else x for i,x in enumerate(nf))
 check(v[0xe000:0xf000]==expected,'Native VRAM contains exact transformed French font '+name)
base=Path('work/emulation/alpha24_config_integrated/snesWorkRam.bin').read_bytes();toggle=Path('work/emulation/alpha24_toggle_integrated/snesWorkRam.bin').read_bytes()
check((base[0x1d6a]^toggle[0x1d6a])&15==15,'All four option bits respond to native directional input')
# First three controller cells contain TOUCHE; the fourth contains only S.
width,points=u.layout('TOUCHES',True);check(width==28 and max(x for x,y in u.layout('TOUCHE',True)[1])<24,'Default plural shares the complete singular TOUCHE in three cells')
Path('outputs/treasure_hunter_fr/verification_reglages.json').write_text(json.dumps(dict(checks=checks,built_sha256=hashlib.sha256(b).hexdigest(),native_runs=['alpha24_config_integrated','alpha24_custom_integrated','alpha24_toggle_integrated'],limitations=['Targeted settings and seeded route tests; no full playthrough.','Controller commands now translated; further paths still require review.','Blank glyph4F use beyond audited menu templates and settings streams still requires wider path coverage.']),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
