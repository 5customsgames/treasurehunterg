from pathlib import Path
import sys
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_codec import pc_to_cpu
r=bytearray(Path('work/treasure_hunter_fr_alpha18_candidate.sfc').read_bytes());at=0x3f1000
b=bytearray();labels={};fix=[]
def put(h):b.extend(bytes.fromhex(h))
def branch(op,label):put(op+'00');fix.append((len(b)-1,label))
put('08c23048da5a8be230f47e7eababaff0fe7f c902');branch('f0','skip');put('c900');branch('f0','original')
put('a9008ff0fe7f a2ff b50048cae0ffd0f8 a21f bdc01848cae0ffd0f7 a9288d5f1b8d601b8d611b8d621b8d631ba9ff8d641ba93322e5c782 e230 a200689dc018e8e020d0f7 a200689500e8d0fa a9028ff0fe7f')
labels['skip']=len(b);put('abc2307afa68286b')
labels['original']=len(b);put('abc2307afa68288bf48484ababda5c11e384')
for i,l in fix:
 d=labels[l]-(i+1);assert -128<=d<128;b[i]=d&255
assert r[at:at+len(b)]==b'\xff'*len(b);r[at:at+len(b)]=b;r[0x2630d:0x26311]=b'\x5c'+pc_to_cpu(at).to_bytes(3,'little');Path('work/diagnostics/alpha18_combat_learning_wide.sfc').write_bytes(r)
