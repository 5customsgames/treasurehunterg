from pathlib import Path
b=bytearray(Path('work/diagnostics/alpha25_extended_font_probe.sfc').read_bytes());r=Path('work/roms/en.sfc').read_bytes();start=0x12b94;end=0x12c2c;code=bytearray(r[start:end]);print('clone bytes',len(code),code[-8:].hex());assert code[-1]==0x6b
# Original output stores are absolute,X addresses3000..300F; convert in place2000.
count=0
for i in range(len(code)-2):
 if code[i]==0x9d and code[i+2]==0x30 and code[i+1]<16:code[i+2]=0x20;count+=1
assert count==16,count
body=0x179c0;cpu=0x8000+(body&32767);needle=bytes.fromhex('4c9fab');where=code.find(needle);assert where>=0;code[where+1:where+3]=(cpu+0xb).to_bytes(2,'little')
assert b[body:body+len(code)]==b'\xff'*len(code);b[body:body+len(code)]=code
assert b[0x10473:0x1047b]==bytes.fromhex('a901853f2294ab82');b[0x10474]=2;b[0x10478:0x1047a]=cpu.to_bytes(2,'little')
assert b[0x104a2:0x104ad]==bytes.fromhex('0101180010007000307e80');b[0x104a6]=0x20;b[0x104aa]=0x20
Path('work/diagnostics/alpha25_inplace_font_probe.sfc').write_bytes(b);print('in-place clone',hex(body),'descriptor',b[0x104a2:0x104ad].hex())
