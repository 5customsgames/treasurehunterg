from pathlib import Path
import sys,json,hashlib,struct,copy
sys.path.insert(0,str(Path('outputs/treasure_hunter_fr').resolve()));import thg_interface as u
from thg_lz import decompress
r=Path('work/roms/en.sfc').read_bytes();b=Path('work/treasure_hunter_fr_alpha27_candidate.sfc').read_bytes();p=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'));rows=[x for x in p['assets'] if x['family']=='interface_graphics'];checks=[]
def check(x,name):
 assert x,name
 checks.append(name);print('PASS',name)
stream=u.custom_stream(r,rows);body=0x10000+(b[u.CUSTOM_OPERANDS[0]]|b[u.CUSTOM_OPERANDS[1]]<<8)
check(b[body:body+len(stream)]==stream and r[body:body+len(stream)]==b'\xff'*len(stream),'Private customization stream occupies verified bank83 free space')
check(b[u.CUSTOM_SOURCE:u.CUSTOM_END]==u.CUSTOM_ORIGINAL==r[u.CUSTOM_SOURCE:u.CUSTOM_END],'Original customization stream and final FF preserved')
check(all(b[i]==r[i] for i in range(0x15517,0x15534) if i not in u.CUSTOM_OPERANDS),'Only pointer operands change; all customization setup code preserved')
check(b[0x15560:0x155d8]==r[0x15560:0x155d8] and b[0x15672:0x156f6]==r[0x15672:0x156f6],'Binding-swap, exit and button-icon routines remain identical')
check(u.custom_stream(r,[]) is None,'No selected customization field produces no private stream')
only=[dict(id='U019.message',french='TERMINER')]
check(u.config_stream(r,only).count(bytes.fromhex('9192939400'))==2,'Editing only TERMINER redirects both unedited cursor options to existing MEMORY glyphs')
check(u.config_stream(r,only).count(bytes.fromhex('8f90'))==0,'Partial customization cannot draw TERMINER as a cursor-memory option')
check(u.custom_stream(r,only).count(bytes.fromhex('696a6b00'))==2,'Editing only TERMINER preserves both untranslated SELECT glyph groups')
check(u.custom_stream(r,only).endswith(bytes.fromhex('8f908bb1ff')),'Only selected end-command expands in its partial stream')
try:u.custom_stream(r[:u.CUSTOM_END-1]+b'\x00'+r[u.CUSTOM_END:],rows)
except ValueError:check(True,'Changing the customization FF terminator is rejected')
else:raise AssertionError('guard')
nf,fn=decompress(b,u.FONT);nm,mn=decompress(b,u.MAP);origf,origm=u.source_resources(r)
blank=(0x4b,0x84,0x87,0x68,0x6c,0x8a,0xe0)
check(all(not any(origf[t*16:(t+1)*16]+origf[(t+16)*16:(t+17)*16]) for t in blank),'All extension tile pairs originally contain only blank pixels')
for off in range(0,len(origm)-1,2):
 old=struct.unpack_from('<H',origm,off)[0];t=(old&1023)-512
 if t in blank or t-16 in blank:
  new=struct.unpack_from('<H',nm,off)[0];check(new&1023==(0x264 if t in blank else 0x274),'Old static blank image retained at '+hex(off))
d=Path('work/emulation/alpha27_current_world_custom');manifest=json.loads((d/'run_manifest.json').read_text());v=(d/'snesVideoRam.bin').read_bytes()
check(manifest['exit_code']==0 and manifest['completed_frames']=='25420' and manifest['rom_sha256']==hashlib.sha256(b).hexdigest(),'Native customization run completed for current build')
fields=[(7,16,(0x48,0x49,0x4a,0x4b)),(11,16,(0x48,0x49,0x4a,0x4b)),(11,12,(0xae,0xaf,0x84,0x87)),(13,12,(0x2e,0x2f,0x68)),(13,16,(0x69,0x6a,0x6b,0x6c)),(15,6,(0x8e,0x8f,0x8a,0xe0))]
for row,col,tiles in fields:
 for dy in (0,1):
  actual=struct.unpack_from('<'+str(len(tiles))+'H',v,0x8000+(row+dy)*64+col*2)
  check(tuple(x&1023 for x in actual)==tuple(512+t+dy*16 for t in tiles),'Native full word tiles row '+str(row+dy)+' col '+str(col))
check(struct.unpack_from('<H',v,0x8000+7*64+15*2)[0]!=struct.unpack_from('<H',v,0x8000+9*64+15*2)[0],'Menu1 and Menu2 use distinct native number glyphs')
for frame in [24550,24650,25100]:
 a=json.loads((Path('work/emulation/alpha27_release_rebind')/f'bindings_{frame}.json').read_text());control=json.loads((Path('work/emulation/alpha24_rebind_control23')/f'bindings_{frame}.json').read_text());check(a==control,'Translated controls match baseline bindings/state at frame '+str(frame))
a=json.loads(Path('work/emulation/alpha27_release_rebind/bindings_24550.json').read_text());z=json.loads(Path('work/emulation/alpha27_release_rebind/bindings_24650.json').read_text());end=json.loads(Path('work/emulation/alpha27_release_rebind/bindings_25100.json').read_text())
check(a['bindings']==[0x1010,0x8080,0x2020,0x4040] and z['bindings']==[0x1040,0x8080,0x2020,0x4010],'Assigning B swaps only the native X/B low-byte bindings')
check(z['bindings']==end['bindings'] and end['cursor']==4,'Bindings remain after selecting TERMINER and returning to settings')
for name,hashval in [('alpha27_release_rebind',hashlib.sha256(b).hexdigest()),('alpha24_rebind_control23',hashlib.sha256(Path('work/treasure_hunter_fr_alpha23_candidate.sfc').read_bytes()).hexdigest())]:
 m=json.loads((Path('work/emulation')/name/'run_manifest.json').read_text());check(m['exit_code']==0 and m['completed_frames']=='25220' and m['rom_sha256']==hashval,'Rebind test completed with identified ROM '+name)
Path('outputs/treasure_hunter_fr/verification_personnalisation.json').write_text(json.dumps(dict(checks=checks,built_sha256=hashlib.sha256(b).hexdigest(),limitations=['Targeted controller layout and binding-swap comparison only.','Other consumers of shared graphic glyphs and full gameplay require further coverage.']),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
