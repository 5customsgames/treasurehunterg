import sys,json,hashlib,struct,copy
from pathlib import Path
sys.path.insert(0,str(Path('outputs/treasure_hunter_fr').resolve()))
import thg_interface as u
from thg_lz import decompress
r=Path('work/roms/en.sfc').read_bytes();j=Path('work/roms/jp.sfc').read_bytes();b=Path('work/treasure_hunter_fr_alpha24_candidate.sfc').read_bytes()
p=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'));rows=[x for x in p['assets'] if x['family']=='interface_graphics'];checks=[]
def check(x,name):
 assert x,name
 checks.append(name);print('PASS',name)
f,m=u.source_resources(r);nf,fn=decompress(b,u.FONT);nm,mn=decompress(b,u.MAP)
for off,capacity in [(u.FONT,u.FONT_CAPACITY),(u.MAP,u.MAP_CAPACITY)]:
 _,size=decompress(j,off);check(size==capacity,'Japanese original stream ends at following resource '+hex(off))
 pointers=[0x2f0000+struct.unpack_from('<H',r,0x2f8000+i*2)[0] for i in range(16)]
 check(not any(off<x<off+capacity for x in pointers),'No other resource pointer enters allocation '+hex(off))
for off,data in u.build(r,rows):
 check(b[off:off+len(data)]==data,'Builder writes independently recompressed interface '+hex(off))
 cap=u.FONT_CAPACITY if off==u.FONT else u.MAP_CAPACITY
 check(len(data)<=cap and b[off+len(data):off+cap+32]==r[off+len(data):off+cap+32],'Allocation tail and following resource preserved '+hex(off))
allowed_font={tile*16+i for _,_,_,cols,_,_ in u.FIELDS for c in cols for tile in (c,c+16) for i in range(16)}
allowed_map={off+y*64+i for _,_,_,cols,refs,_ in u.FIELDS for off in refs for y in (0,1) for i in range(len(cols)*2)}
check(all(x==y or i in allowed_font for i,(x,y) in enumerate(zip(f,nf))),'All unrelated glyphs outside declared fields preserved')
allowed_map.update(i+j for i in range(0,len(m)-1,2) if struct.unpack_from('<H',m,i)[0]&1023 in (0x24f,0x25f,0x24b,0x25b,0x284,0x294,0x287,0x297,0x268,0x278,0x26c,0x27c,0x28a,0x29a,0x2e0,0x2f0) for j in (0,1))
check(all(x==y or i in allowed_map for i,(x,y) in enumerate(zip(m,nm))),'Only declared menu and shared inventory references change')
for row,field in zip(rows,u.FIELDS):
 check(u.validate_text(row['id'],row['french'])[1][0]<=len(field[3])*8,'French label fits '+row['id'])
 for off in field[4]:
  check(struct.unpack_from('<'+str(len(field[3]))+'H',nm,off)==tuple(0x2200+c for c in field[3]),'Native template reference '+hex(off))
for name in ['alpha24_main_menu','alpha24_inventory']:
 d=Path('work/emulation')/name;manifest=json.loads((d/'run_manifest.json').read_text());v=(d/'snesVideoRam.bin').read_bytes()
 check(manifest['exit_code']==0 and manifest['rom_sha256']==hashlib.sha256(b).hexdigest(),'Native run completed for current ROM '+name)
 check((d/'decoded_DF89BE_7E2000.bin').read_bytes()==nf and (d/'decoded_DF9BB2_7EC000.bin').read_bytes()==nm,'Native decompressor returns exact French resources '+name)
 expected=bytes(x | (~nf[i+1]&255) if i%2==0 else x for i,x in enumerate(nf))
 check(v[0xe000:0xf000]==expected,'Native VRAM contains exact transformed French font '+name)
check(u.ACCENT_BASE['É']=='E' and u.ACCENT_BASE['Ç']=='C','Accent mappings retain acute and cedilla bases')
try:u.validate_text('U000.message','W'*10)
except ValueError:check(True,'Oversized label rejected before ROM writes')
else:raise AssertionError('width')
Path('outputs/treasure_hunter_fr/verification_interface.json').write_text(json.dumps(dict(checks=checks,built_sha256=hashlib.sha256(b).hexdigest(),limits='Targeted main-menu and seeded-inventory runs, not a complete playthrough.'),ensure_ascii=False,indent=2),encoding='utf-8')
