import sys,struct,json
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
r=Path('work/roms/jp.sfc').read_bytes();v,_=decompress(r,0x162fd9);target=[]
for tile in [0x87,0x97]:
 for y in range(8):
  bits=0
  for x in range(8):
   z=sum(((v[tile*32+(bit//2)*16+y*2+bit%2]>>(7-x))&1)<<bit for bit in range(4))
   if z:bits|=1<<(15-x)
  target.append(bits)
chars=json.loads(Path('outputs/treasure_hunter_fr/jp_characters.json').read_text(encoding='utf-8'))['characters']
scores=[]
for code in range(1,0x400):
 rows=struct.unpack_from('<11H',r,0x109f00+(code-1)*22)
 score=sum((a^b).bit_count() for a,b in zip(target,rows));scores.append((score,code,chars.get(f'{code:03X}','?')))
print(sorted(scores)[:12]);print('target',[hex(x) for x in target[:11]])
for code in [0xcf,0xd1]:print(hex(code),[hex(x) for x in struct.unpack_from('<11H',r,0x109f00+(code-1)*22)])
