from pathlib import Path
import re
r=Path('work/roms/en.sfc').read_bytes()
pat=bytes.fromhex('a9')+b'(.)'+bytes.fromhex('8dd718a9')+b'(.)'+bytes.fromhex('8dd818a9')+b'(.)'+bytes.fromhex('8dd918')
for m in re.finditer(pat,r,re.S):
 low,hi,bank=[x[0] for x in m.groups()];addr=bank<<16|hi<<8|low;pc=(bank&127)*0x8000+(addr&32767)
 if pc<len(r):
  end=r.find(b'\xff',pc,pc+512);print(hex(m.start()),hex(addr),r[pc:end].hex())
