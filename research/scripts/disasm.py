import json,sys
from pathlib import Path
ops=json.loads(Path('work/opcodes.json').read_text())
rom=Path('work/roms/en.sfc').read_bytes()
def disasm(start,end,flags=0x30):
 p=start
 while p<end:
  op=rom[p];mode=ops['modes'][op];name=ops['names'][op]
  n=(2 if flags&0x20 else 3) if mode=='ImmM' else (2 if flags&0x10 else 3) if mode=='ImmX' else ops['sizes'][mode]
  raw=rom[p:p+n];v=int.from_bytes(raw[1:],'little');arg='' if n==1 else f'${v:0{(n-1)*2}X}'
  if mode.startswith('Imm'):arg='#'+arg
  if mode in ('Rel','RelLng'):arg=f'${p+n+int.from_bytes(raw[1:],"little",signed=True):06X}'
  if 'DirIndLng' in mode:arg='['+arg+']'
  elif 'Ind' in mode:arg='('+arg+')'
  if 'IdxX' in mode:arg+=',X'
  if 'IdxY' in mode:arg+=',Y'
  print(f'{p:06X}  {raw.hex(" "):11} {name:3} {arg}')
  if op==0xc2:flags&=~v
  if op==0xe2:flags|=v
  p+=n
if __name__=='__main__':disasm(int(sys.argv[1],16),int(sys.argv[2],16),int(sys.argv[3],16) if len(sys.argv)>3 else 0x30)
