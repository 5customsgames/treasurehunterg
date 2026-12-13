from pathlib import Path
import sys,json,hashlib,struct
sys.path.insert(0,'outputs/treasure_hunter_fr')
import thg_project as p
from thg_codec import encode,glyph_width,french_font
from thg_inventory_commands import Assembler
base=Path('work/roms/en.sfc').read_bytes();rom=bytearray(Path('work/diagnostics/alpha28_announcements_direct.sfc').read_bytes());font=french_font(base)
report=json.loads(Path('work/battle_announcements_direct28.json').read_text(encoding='utf-8'));grid,taunt=report['changes'];table=0x27cc3;body=0x278a8
basewidth=p.encoded_widths(encode(grid['french']),base,font)[0]-21
columns=bytes(max(0,min(15,(240-basewidth-sum(glyph_width(base,int(d)+1,font) for d in str(value))+8)//16)) for value in range(256))
assert rom[table:table+256]==b'\xff'*256;rom[table:table+256]=columns
old=bytes.fromhex('22caffdf');hook=base.index(old);assert base.find(old,hook+1)==-1
asm=Assembler();asm.emit('22caffdf 08c23048da5a8be230a97e48ab adc318c984');asm.branch('d0','done');asm.emit('c220 adc118 c9'+(p.pc_to_cpu(grid['body'])+2&65535).to_bytes(2,'little').hex());asm.branch('f0','grid');asm.emit('c9'+(p.pc_to_cpu(taunt['body'])+2&65535).to_bytes(2,'little').hex());asm.branch('d0','done');asm.emit('e220 a9'+bytes([(240-taunt['widths'][0]+8)//16]).hex()+'8dc918');asm.branch('80','done')
asm.label('grid');asm.emit('adf30129ff00aa e220 bf'+p.pc_to_cpu(table).to_bytes(3,'little').hex()+'8dc918');asm.label('done');asm.emit('c230ab7afa68286b');code=asm.finish();assert rom[body:body+len(code)]==b'\xff'*len(code);rom[body:body+len(code)]=code;rom[hook:hook+4]=b'\x22'+p.pc_to_cpu(body).to_bytes(3,'little')
rom[0x7fdc:0x7fe0]=bytes.fromhex('ffff0000');cs=sum(rom)&65535;struct.pack_into('<HH',rom,0x7fdc,cs^65535,cs)
Path('work/diagnostics/alpha28_announcements_center.sfc').write_bytes(rom);Path('work/battle_announcements_center28.json').write_text(json.dumps({'sha256':hashlib.sha256(rom).hexdigest(),'hook_pc':hook,'helper_pc':body,'helper_bytes':len(code),'columns_pc':table,'grid_base_width':basewidth,'grid_column_for_1':columns[1],'taunt_column':(240-taunt['widths'][0]+8)//16,'changes':report['changes'],'limits':['Diagnostic fixed ROM allocation','Helper preserves registers/flags after native original centering; overrides only column for two relocated sources','Must integrate allocator and verify all other source contexts before release']},ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('Helper',len(code),'bytes; hook',hex(hook),'grid columns',columns[1],columns[255])
