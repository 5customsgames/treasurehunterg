from pathlib import Path
import runpy,json
ns=runpy.run_path('work/prototype_inventory_exit27.py');Asm=ns['Asm'];r=Path('work/treasure_hunter_fr_alpha24_candidate.sfc').read_bytes();b=bytearray(Path('work/diagnostics/alpha27_inventory_exit_probe.sfc').read_bytes())
import sys
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
variant=bytes.fromhex(json.loads(Path('work/inventory_variant_all26.json').read_text(encoding='utf-8'))['font_hex']);base,_=decompress(r,0x2f89be)
def converted(data):return bytes(v|(~data[i+1]&255) if i%2==0 else v for i,v in enumerate(data))
for pc,data in [(0x3f8240,variant),(0x3f9240,converted(variant)),(0x3fa240,base),(0x3fb240,converted(base))]:
 assert r[pc:pc+4096]==b'\xff'*4096;b[pc:pc+4096]=data
b[0x3f8000:0x3f8002]=r[0x3f8000:0x3f8002]
for i,address in enumerate([0xff8240,0xff9240,0xffa240,0xffb240]):
 record=bytes.fromhex('01011800100070')+address.to_bytes(3,'little')+b'\x80';pc=0x3fc240+i*11;assert r[pc:pc+11]==b'\xff'*11;b[pc:pc+11]=record
def helper(raw_descriptor,converted_descriptor,original,back,conditional):
 a=Asm();a.emit('08 c230 48 da 5a 8b e230')
 if conditional:
  a.emit('ad7f18 c90a');a.branch('f0','active');a.emit('c90c');a.branch('f0','active');a.emit('ae8818 e010');a.branch('90','loop');a.emit('a210');a.label('loop');a.emit('ca');a.branch('30','skip');a.emit('bd8918 c90a');a.branch('f0','active');a.emit('c90c');a.branch('f0','active');a.branch('80','loop');a.label('skip');a.branchlong('restoreregs');a.label('active')
 for addr in range(0x3b,0x4d):a.emit(f'a5{addr:02x}48')
 a.emit('ad0018 8901');a.branch('f0','world')
 a.emit(f'a9{raw_descriptor&255:02x}853b a9{raw_descriptor>>8&255:02x}853c');a.branch('80','queue');a.label('world');a.emit(f'a9{converted_descriptor&255:02x}853b a9{converted_descriptor>>8&255:02x}853c');a.label('queue');a.emit('a9ff853d 22c9b580')
 for addr in reversed(range(0x3b,0x4d)):a.emit(f'6885{addr:02x}')
 a.label('restoreregs');a.emit('c230 ab7afa6828');a.label('restored');a.code.extend(original);a.emit('5c'+back.to_bytes(3,'little').hex());return a.finish(),a.labels
metadata=[]
for offset,pc,original,back,condition,desc in [(0x169a4,0x3fc300,'ade3188980',0x82e9a9,False,0xffc240),(0x10096,0x3fc500,'a90522188088',0x82809c,True,0xffc256),(0x1024a,0x3fc700,'641d641f6425',0x828250,True,0xffc256)]:
 code,labels=helper(desc,desc+11,bytes.fromhex(original),back,condition);assert r[pc:pc+len(code)]==b'\xff'*len(code);b[pc:pc+len(code)]=code;cpu=(0x80+pc//32768)<<16|0x8000|(pc%32768);size=len(bytes.fromhex(original));b[offset:offset+size]=b'\x5c'+cpu.to_bytes(3,'little')+b'\xea'*(size-4);metadata.append(dict(hook_pc=offset,hook_cpu=(0x80+offset//32768)<<16|0x8000|(offset%32768),body_cpu=cpu,restored_cpu=cpu+labels['restored'],bytes=len(code),original=original,return_cpu=back));print('ROM DMA hook',hex(offset),len(code))
Path('work/diagnostics/alpha27_inventory_romdma_probe.sfc').write_bytes(b);Path('work/inventory_romdma_hooks27.json').write_text(json.dumps(metadata,indent=2),encoding='utf-8')
