"""Walk backwards from the selector in both reference images, including numeric menus."""
import hashlib,json,re,sys
from pathlib import Path
out=Path(__file__).resolve().parent
o=Path('outputs/treasure_hunter_fr')
sys.path.insert(0,str(o))
import thg_codec as t
e=t.load_rom(sys.argv[1])[1]
j=t.load_rom(sys.argv[2],True)[1]
d=t.Decoder(e)
kanji=json.loads((o/'jp_characters.json').read_bytes())['characters']
kanji.update(json.loads((out.parent/'audit47/glyphes.json').read_bytes()))
catalog=json.loads((o/'projet_fr.json').read_bytes())
prior={x['offset']:x['id'] for x in catalog['entries']+catalog['assets']}
def scan(b):
    res={}
    for m in re.finditer(rb'\xfe\x3b\x01[\x02-\x07\x82-\x87]',b):
        q=m.start()
        p=b.rfind(b'\x0e\x81',max(0,q-128),q)
        if p>=0:res[p+2]=(q,m[0][-1])
    return res
def hx(n):return f'{n:06X}'
en=scan(e)
assert en==scan(j) and len(en)==17
report=[];extra=[]
for p,(q,mode) in en.items():
    text=d.decode(p)
    jp,n=t.japanese_view(j,p,kanji)
    count=mode&127
    assert text['length']==n==q-p+1
    assert text['text'].count('<F8:00>')+1==jp.count('<F8:00>')+1==count
    h=e.rfind(b'\x0d\x71',p-20,p)
    assert h>=0 and e[h:p]==j[h:p]
    addr=t.pc_to_cpu(h)
    call=b'\x37'+addr.to_bytes(3,'little')
    refs=[hx(m.start()) for m in re.finditer(re.escape(call),e)]
    row=dict(pc=hx(p),cpu=hx(t.pc_to_cpu(p)),header_pc=hx(h),header=e[h:p].hex(),
             raw_hex=e[p:q+1].hex(),jp_raw_hex=j[p:q+1].hex(),english=text['text'],
             japanese=jp,tail=e[q:q+4].hex(),count=count,mode=mode,prior=prior.get(p),calls37=refs)
    report.append(row)
    if p not in (0xf39f2,0xf3a0b):continue
    caller={0xf39f2:0xf3815,0xf3a0b:0xf3835}[p]
    assert p not in prior and e[caller:caller+4]==j[caller:caller+4]==call
    assert e[caller+4:caller+8]==j[caller+4:caller+8]==bytes.fromhex('3c810170')
    assert e[q+8]==j[q+8]==0x38
    extra.append(dict(id='D'+hx(p),family='audit49',category='event_choices',kind='message',
        offset=p,length=n,raw_hex=row['raw_hex'],english=text['text'],references=text['refs'],
        controls=text['controls'],japanese=jp,jp_raw_hex=row['jp_raw_hex'],jp_alignment='record_pointer',
        subject='Code de la grenouille · liste '+str(len(extra)+1),
        confidence='candidate',build_support='choice_stream',active=True,french='',status='todo',
        note='Conserver les indices de réponse. Le japonais distingue les syllabes. L’anglais utilise les chiffres 1, 2 et 3. Appel ROM '+hx(caller)+'. Affichage à vérifier.'))
assert len(extra)==2
for path,rows in [(out/'choices.json',report),(o/'audit_choices50.json',extra)]:
    path.write_bytes((json.dumps(rows,ensure_ascii=False,indent=2)+'\n').encode())
    print(path,hashlib.sha256(path.read_bytes()).hexdigest())
