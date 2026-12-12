from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes();print('data',r[0x28888:0x288b0].hex());hits=[];k=0
while True:
 a=r.find(bytes.fromhex('8d88'),k)
 if a<0:break
 hits.append((hex(a),r[max(0,a-5):a+7].hex()));k=a+1
print(hits[:40],len(hits))
