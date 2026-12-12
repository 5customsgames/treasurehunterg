from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes()
def dec(a):
 start=a;out=bytearray()
 while True:
  n=r[a];a+=1
  if n==0:return out,a-start
  if n<128:out.extend(r[a:a+n]);a+=n
  else:
   dist=r[a]+1;a+=1
   if dist>len(out):raise ValueError((hex(a),dist,len(out)))
   for i in range((n&127)+3):out.append(out[-dist])
  if len(out)>65536:raise ValueError('limit')
for a in [0x2f8020,0x2f89be,0x2f941e]:
 try:o,n=dec(a);print(hex(a),len(o),hex(a+n));Path('work/resource_'+hex(a)[2:]+'.bin').write_bytes(o)
 except Exception as e:print(e)
