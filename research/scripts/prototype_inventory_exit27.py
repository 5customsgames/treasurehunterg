from pathlib import Path
import runpy,json
ns=runpy.run_path('work/prototype_inventory_switch26.py');BaseAsm=ns['Asm'];r=Path('work/treasure_hunter_fr_alpha24_candidate.sfc').read_bytes();b=bytearray(Path('work/diagnostics/alpha26_inventory_switch_probe.sfc').read_bytes());b[0x155d8:0x155dd]=r[0x155d8:0x155dd]
class Asm(BaseAsm):
 def __init__(self):super().__init__();self.long=[]
 def branchlong(self,n):self.emit('820000');self.long.append((len(self.code)-2,n))
 def finish(self):
  super().finish()
  for p,n in self.long:self.code[p:p+2]=(self.labels[n]-(p+2)).to_bytes(2,'little',signed=True)
  return bytes(self.code)
def helper(original,back):
 a=Asm();a.emit('08 c230 48 da 5a 8b e230 ad7f18 c90a');a.branch('f0','active');a.emit('c90c');a.branch('f0','active');a.emit('ae8818 e010');a.branch('90','loop');a.emit('a210');a.label('loop');a.emit('ca');a.branch('30','skip');a.emit('bd8918 c90a');a.branch('f0','active');a.emit('c90c');a.branch('f0','active');a.branch('80','loop');a.label('skip');a.branchlong('restoreregs');a.label('active')
 for addr in range(0x3b,0x4d):a.emit(f'a5{addr:02x}48')
 a.emit('a920853c a97e853d a902853e a9df8540 22faad80 ad0018 8901');a.branch('f0','world');a.emit('a997853b a984853c a982853d 22c9b580');a.branch('80','done');a.label('world');a.emit('226b8482');a.label('done')
 for addr in reversed(range(0x3b,0x4d)):a.emit(f'6885{addr:02x}')
 a.label('restoreregs');a.emit('c230 ab7afa6828');a.label('restored');a.code.extend(original);a.emit('5c'+back.to_bytes(3,'little').hex());return a.finish(),a.labels
metadata=[]
for offset,pc,expected,back in [(0x10096,0x3fa200,'a90522188088',0x82809c),(0x1024a,0x3fa400,'641d641f6425',0x828250)]:
 original=bytes.fromhex(expected);assert b[offset:offset+6]==original;code,labels=helper(original,back);assert r[pc:pc+len(code)]==b'\xff'*len(code);b[pc:pc+len(code)]=code;cpu=(0x80+pc//0x8000)<<16|0x8000|(pc%32768);b[offset:offset+6]=b'\x5c'+cpu.to_bytes(3,'little')+b'\xea\xea';metadata.append(dict(hook_pc=offset,hook_cpu=(0x80+offset//0x8000)<<16|0x8000|(offset%32768),body_pc=pc,body_cpu=cpu,restored_cpu=cpu+labels['restored'],bytes=len(code),original=expected,return_cpu=back));print('Restore hook',hex(offset),'helper bytes',len(code))
Path('work/diagnostics/alpha27_inventory_exit_probe.sfc').write_bytes(b);Path('work/inventory_exit_hooks27.json').write_text(json.dumps(metadata,indent=2),encoding='utf-8')
