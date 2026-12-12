from pathlib import Path
import sys,json
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import compress_optimal
r=Path('work/treasure_hunter_fr_alpha24_candidate.sfc').read_bytes();b=bytearray(Path('work/diagnostics/alpha26_inventory_variant_all.sfc').read_bytes());b[0x2f89be:0x2f941e]=r[0x2f89be:0x2f941e]
font=bytes.fromhex(json.loads(Path('work/inventory_variant_all26.json').read_text(encoding='utf-8'))['font_hex']);packed=compress_optimal(font)
assert r[0x3f8000:0x3f8002]==b'\xff'*2;assert r[0x3f8240:0x3f8240+len(packed)]==b'\xff'*len(packed);b[0x3f8000:0x3f8002]=bytes.fromhex('4082');b[0x3f8240:0x3f8240+len(packed)]=packed
class Asm:
 def __init__(self):self.code=bytearray();self.labels={};self.branches=[]
 def emit(self,s):self.code.extend(bytes.fromhex(s))
 def label(self,n):self.labels[n]=len(self.code)
 def branch(self,op,n):self.emit(op+'00');self.branches.append((len(self.code)-1,n))
 def finish(self):
  for p,n in self.branches:
   delta=self.labels[n]-(p+1);assert -128<=delta<=127;self.code[p]=delta&255
  return bytes(self.code)
def helper(index,bank,original,back):
 a=Asm();a.emit('08 c230 48 da 5a 8b e230')
 for addr in range(0x3b,0x4d):a.emit(f'a5{addr:02x}48')
 a.emit(f'a920853c a97e853d a9{index:02x}853e a9{bank:02x}8540 22faad80 ad0018 8901');a.branch('f0','world')
 a.emit('a997853b a984853c a982853d 22c9b580');a.branch('80','done');a.label('world');a.emit('226b8482');a.label('done')
 for addr in reversed(range(0x3b,0x4d)):a.emit(f'6885{addr:02x}')
 a.emit('c230 ab7afa6828');a.code.extend(original);a.emit('5c'+back.to_bytes(3,'little').hex());return a.finish()
for offset,pc,index,bank,expected,back in [(0x169a4,0x3fa000,0,0xff,'ade3188980',0x82e9a9),(0x155d8,0x3fa200,2,0xdf,r[0x155d8:0x155dd].hex(),0x82d5dd)]:
 original=bytes.fromhex(expected);assert b[offset:offset+5]==original;code=helper(index,bank,original,back);assert r[pc:pc+len(code)]==b'\xff'*len(code);b[pc:pc+len(code)]=code;cpu=(0x80+pc//0x8000)<<16|0x8000|(pc%0x8000);b[offset:offset+5]=b'\x5c'+cpu.to_bytes(3,'little')+b'\xea';print('Hook',hex(offset),'helper',hex(pc),len(code))
Path('work/diagnostics/alpha26_inventory_switch_probe.sfc').write_bytes(b)
