"""Depuis la racine : python -B research/audit47/audit.py D:/en.sfc D:/jp.sfc"""
import sys,json,re,hashlib,collections,contextlib,io,runpy
from pathlib import Path as P
o=P('outputs/treasure_hunter_fr')
r=P('research/reports')
out=P(__file__).parent
sys.path.insert(0,str(o))
import thg_codec as t, thg_lz, thg_tool
def read(p):return json.loads(p.read_bytes())
def save(k,v):
 (out/(k+'.json')).write_text(json.dumps(v,ensure_ascii=False,indent=1)+'\n',encoding='utf8')
def sha(b):return hashlib.sha256(b).hexdigest()
def num(b):return int.from_bytes(b,'little')
def hx(p):return f'{p:06X}'
def cpu(p):return hx(t.pc_to_cpu(p))
c=read(o/'projet_fr.json')
m=read(o/'dialog_source_roots.json')
e,j=[P(f).read_bytes() for f in sys.argv[1:]]
assert sha(e)==c['source_sha256']==m['source_sha256']
assert sha(j)==c['japanese_sha256']==m['japanese_sha256']
d=t.Decoder(e)
K=read(o/'jp_characters.json')['characters']
# Lecture visuelle 16x11, complément expérimental séparé du produit.
plus=dict(zip('293 0D7 0D6 0B3 0B6 184 16A 202 1CE 11B 161 132 199 0C0 192 171 0D0 134 20B 1F0 12E 224 18F 111 11F 22B 1AE 159 16E 190 1CF 0F1 133 0EB 320 175 160 166 1B9 37B 123 163 1C2 196 226 122 324 144 225 37C 22D 131 20C 120 11C 13B 2D5 2D6 162'.split(),
'味持王G今所様最後買楽身体助元部海度調玉化塔島道売近空教消心危逃外宿待階奥君四都紙乗向全年立港忘敗市起器父引食記（）船',strict=True))
plus.update({'0E2':'使','0E5':'入','0EC':'家'})
K.update(plus)
save('glyphes',plus)
a=c['entries']+c['assets']
catalog={x['offset'] for x in a}
assert set(m['offsets'])<=catalog
cover=bytearray(len(e))
for x in a:
 p=x['offset'];l=x['length'];cover[p:p+l]=b'\1'*l
def jp(p):
 try:
  s,n=t.japanese_view(j,p,K,512)
  return s,j[p:p+n].hex()
 except (IndexError,ValueError,KeyError):return None,''
def en(p):
 try:return d.decode(p,512)
 except (IndexError,ValueError,KeyError):return {}
def loc(p):return dict(pc=hx(p),cpu=cpu(p),banque=cpu(p)[:2])
def fiche(x):
 p=x['offset']
 z=dict(x,**loc(p),classe='probable' if x.get('confidence')=='candidate' else 'confirmé',preuve='catalogue Alpha46',validation=x.get('status'),contexte=x.get('subject') or x['family'])
 if x['id'] in ('D061AB6','D1A53BA','D1B538C','D2DB3C7'):z['classe']='non résolu'
 z['jp_relecture']=re.sub('<J:(...)>',lambda h:plus.get(h[1],h[0]),x.get('japanese') or '')
 return z
existing=[fiche(x) for x in a]
inv={}
def add(p,f,grade,proof,y=None,ptr=None):
 y=p if y is None else y
 if p in inv:
  if ptr is not None:inv[p]['pointeurs'].append(hx(ptr))
  return
 z=en(p);s,raw=jp(y);n=z.get('length',0)
 inv[p]=dict(id='D'+hx(p),**loc(p),offset=p,length=n,raw_hex=e[p:p+n].hex(),avant=e[p-8:p].hex(),english=z.get('text'),japanese=s,jp_pc=hx(y),jp_raw_hex=raw,french=next((x['french'] for x in a if x['offset']==p),None),contexte=f,type=f,references=z.get('refs',[]),commandes=z.get('controls',[]),pointeurs=[] if ptr is None else [hx(ptr)],classe=grade,preuve=proof,validation='statique, affichage à vérifier',catalogue=p in catalog,alignement='index commun' if ptr is not None else 'même PC hypothétique')
hist=read(next(r.glob('alpha46*')))
for x in hist['remaining_candidates']:add(x['offset'],'Alpha39/46','non résolu','candidat historique')
for x in m['rejected_roots']:add(x['offset'],'rejet historique','non résolu',x['reason'])
for x in read(next(r.glob('*45_event*')))['unresolved_pointer_candidates']:add(int(x['offset_hex'],16),'Alpha45','non résolu',x)
for x in read(next(r.glob('*44_source*')))['complementary_scan']['ids']:add(int(x[1:],16),'Alpha44','non résolu','0F EN seul')

for x in read(next(r.glob('*45_event*')))['new_roots']:add(x['offset'],'Alpha45','non résolu',x['descriptor_pointer'])
for p in (0x2f61b,0xa267f,0xa74f4,0x2f828e,0x2f858c,0x2f8c9e):
 inv[p].update(classe='faux positif',validation='faux début autonome',preuve=next(x['reason'] for x in m['rejected_roots'] if x['offset']==p))
assert e[0x15075d:0x15075d+19]==bytes.fromhex('85 3b 8b a9 84 48 ab a0 00 b9 d0 f7 f0 2e cd 48 1b d0 22')
battle=[]
for i in range(0x277d0,0x27893,5):
 p,y=[0x18000+num(b[i+3:i+5]) for b in (e,j)]
 assert e[i:i+3]==j[i:i+3] and e[p:p+2]==b'\xf8\x1e' and jp(y)[0]
 battle.append([hx(i),e[i:i+3].hex(),hx(p),hx(y)])
 add(p,'combat','confirmé','39 enregistrements homologues, pointeur +3 banque 84, F8:1E',y,i+3)
assert e[0x27893]==j[0x27893]==0
for h in re.finditer(b'\xf8\x1e',e[0x278a8:0x27cd0]):
 p=h.start()+0x278a8
 if p not in inv:add(p,'combat hors table','probable','F8:1E sans lien établi, JP même PC non fiable')
def aligned(p):
 if cover[p]:return
 z=en(p);n=z.get('length',0)
 if n<3 or z['opaque'] or any(cover[p:p+n]):return
 s,raw=jp(p)
 if len(raw)!=2*n or j[p+n-1]!=e[p+n-1]:return
 if not re.search('[a-zA-Z]',re.sub('<.*?>','',z['text'])):return
 return z
patterns=['0e00','0e01','0e81','f00000','0f','10','f81a','f802','0000','0100']
for sig in patterns:
 for h in re.finditer(re.escape(bytes.fromhex(sig)),e[:len(j)]):
  p=h.start() if sig in ('f81a','f802') else h.end()
  if p in inv:continue
  z=aligned(p)
  if not z:continue
  same=e[p:p+z['length']]==j[p:p+z['length']]
  if same:
   if sig not in ('0000','0100','10'):add(p,sig,'non résolu','aligné, octets communs, sens à établir')
   continue
  grade='probable'
  f='événement '+sig
  if sig in ('0e00','0e01','f00000') or sig=='0e81' and '<F8:00>' in z['controls'] or p in (0x15147,0x9e08b,0x1909a3,0xfbc4a,0x150d52,0xa9135,0xb3988,0x9eff6,0x9dd8e,0x9ddc3,0x9ddf2,0x29426,0x2945e,0x1b7449,0x1b747a,0x1b74aa,0x5dc69,0x5dc98,0x5df2a):grade='confirmé'
  if sig=='0e81' and '<F8:00>' in z['controls']:f='choix F8:00'
  if sig=='0f' and e[p-4:p]==bytes.fromhex('0d90040f'):f='suite de fenêtre'
  if sig in ('0000','0100') and grade!='confirmé':grade='non résolu'
  add(p,f,grade,'EN et JP décodables, même fin, motif '+sig)
for p,v in inv.items():
 for b in range(max(0,p-512),p):
  if b in inv and inv[b]['classe']=='confirmé' and b+inv[b]['length']==p+v['length']:
   v.update(classe='non résolu',imbrique=hx(b));break



inv[0x1edd8e]['preuve']='91:DD8E = PC 08DD8E, pas BD:DD8E. Lien réfuté seulement.'
for p in (0x8738a,0x87906,0xa24e9,0xa2aad,0x5d71a):
 inv[p].update(classe='non résolu',preuve='chevauche un flux mieux délimité')
for p in (0x82a32,0x9e0fe):
 inv[p].update(classe='non résolu',preuve='0F interne possible, contrôler le début')
add(0x9e0fc,'don','non résolu','JP commence par ギヴ, EN 9A 0F avant le texte')
for p in (0x2793f,0x2796c,0x27979):
 inv[p]['alignement']='JP même PC sans garantie, non apparié'
# Tables d'en-tête LoROM avec offsets croissants et flux LZ bornés.
lz=[];banks=[];tables=[];runs=[]
for lang,rom in [('EN',e),('JP',j)]:
 for b in range(0,len(rom),32768):
  block=rom[b:b+32768];head=num(block[:2])-32768
  banks.append(dict(lang=lang,pc=hx(b),bank=cpu(b)[:2],sha256=sha(block),different=sum(x!=y for x,y in zip(block,j[b:b+32768])) if b<len(j) else None,cat=sum(b<=p<b+32768 for p in catalog),pistes_EN=sum(b<=p<b+32768 for p in inv)))
  if not 4<=head<=2048 or head%2:continue
  ptr=[num(block[i:i+2])-32768 for i in range(0,head,2)]
  if sorted(ptr)!=ptr:continue
  for i,s in enumerate(ptr):
   try:raw,n=thg_lz.decompress(block,s)
   except ValueError:continue
   if len(raw)<32 or s+n>(ptr+[32768])[i+1]:continue
   lz.append(dict(lang=lang,table=hx(b),ptr=hx(b+2*i),pc=hx(b+s),size=n,decoded=len(raw),sha256=sha(raw)))
   if lang=='EN':
    for p,v in inv.items():
     if b+s<=p-1 and p+v['length']<=b+s+n:
      v['lz']=hx(b+s)
      if i+1>=len(ptr) or ptr[i+1]!=s+n or e[p-1]!=15 or not v['length']:continue
      q=b+s;pack=[]
      while q<p+v['length'] and e[q]:
       end=q+(2 if e[q]>=128 else 1+e[q])
       if end>p-1:pack.append([hx(q),e[q],end-q])
       q=end
      v['paquets']=pack
      if len(pack)>1 and v['classe']=='non résolu' and not v['catalogue']:
       v.update(classe='faux positif',preuve='Flux LZ borné par deux pointeurs consécutifs, franchit une commande. Usage secondaire non exclu.',validation='faux découpage brut')
# Tables courtes candidates locales et longues FastROM, deux phases ou trois.
 for width in (2,3):
  for phase in range(width):
   last=-1;count=0
   for i in range(phase,len(rom)-width+1,width):
    w=rom[i]+256*rom[i+1]
    bank=(i>>15)+128 if width==2 else rom[i+2]
    dest=(bank-128)*32768+w-32768
    valid=w>=32768 and bank>=128 and 0<=dest<len(rom)
    if not(valid and count and last<dest<=last+1024 and last//32768==dest//32768):
     if count>=6:runs.append([lang,width,hx(i-count*width),count,hx(first),hx(last)])
     count=0
    if valid:
     if not count:first=dest
     count+=1;last=dest
   if count>=6:runs.append([lang,width,hx(i-(count-1)*width),count,hx(first),hx(last)])
save('series',runs);save('banques',banks);save('lz',lz)
buf,n=thg_lz.decompress(e,0x2dae1f)
assert n==3475 and len(buf)==5120 and ('WRAM '+buf[0x897:0x8bb].hex()) in (out/'trace.txt').read_text()
assert e[0x2d800c:0x2d800e]==bytes.fromhex('1fae')
inv[0x2db3c7].update(classe='faux positif',preuve='DB:800C → DB:AE1F LZ, trace.txt 36 octets WRAM identiques',validation='usage observé LZ, double usage non exclu')
for v in existing:
 if v['offset']==0x2db3c7:v.update(classe='faux positif',preuve='voir trace.txt et inventaire')
save('catalogue',dict(fiches=existing,intro=c['intro'],credits=c['credits']))
maps=[];desc={}
for p in range(0x2e1c8,0x2e786,14):
 if e[p:p+2]!=b'\xad\x90':continue
 w=num(e[p+2:p+5]);maps.append([hx(p),hx(w),j[p:p+14]==e[p:p+14]])
 if w:desc[t.cpu_to_pc(w)]=[]
desc[0x1c307]=[]
for b,arr in desc.items():
 for p in range(b,b+7*256,7):
  if e[p] not in range(1,5) or e[p+1] not in [0,128] or e[p+5]<128 or e[p+6]<128:break
  w=num(e[p+2:p+4])
  arr.append([hx(p),f'{w:04X}',hx(num(e[p+4:p+7])),[hx(q) for q in inv if w>=32768 and (q-1)%32768==w-32768]])
save('descripteurs',dict(table=maps,arrays={hx(k):v for k,v in desc.items()}))
for b,kind,op in thg_tool.TABLES:tables.append([hx(b),kind,f'{op:02X}',255])
tables.extend([['2473F0','JP FD',35],['0277D0','combat +3',39],['016A63','inventaire',25],['02E1C8','AD90 +2',len(maps)]])
save('tables',dict(tables=tables,combat=battle,verbes=[[hx(p),e[p:p+2].hex(),j[p:p+2].hex()] for p in range(0x16a63,0x16a95,2)],jpFD=[[hx(p),hx(0x238000+num(j[p:p+2])),jp(0x238000+num(j[p:p+2]))[0]] for p in range(0x2473f0,0x247436,2)]))
uses=collections.defaultdict(list)
for x in a+list(inv.values()):
 for k in x.get('references',[]):uses[k].append(x['id'])
save('dictionnaires',[dict(v,emplois=sorted(set(uses[k])),lecture=en(v['offset']).get('text')) for k,v in d.refs.items()])
# Reprise de la fonction seule du désassembleur historique, sans son chargement de ROM.
import ast
tree=ast.parse(P('research/scripts/disasm.py').read_text())
tree.body=[f for f in tree.body if isinstance(f,ast.FunctionDef) and f.name=='disasm']
ns=dict(rom=e,ops=read(r/'opcodes.json'))
exec(compile(tree,'disasm.py','exec'),ns)
with (out/'65816.txt').open('w',encoding='utf8') as f,contextlib.redirect_stdout(f):
 for p,end,flags in [(0x2e4b,0x2e56,0x20),(0x2e56,0x2eb5,0x20),(0x26843,0x26874,0x30),(0x27f46,0x27f56,0x10),(0x27f56,0x27f61,0x30),(0x27f61,0x27f6c,0x30),(0x27f6c,0x27f77,0x30),(0x27f77,0x27f7e,0x30),(0x2778c,0x277c0,0x30),(0x15075d,0x15079a,0x30),(0x8dc3d,0x8dc49,0x30),(0x8dd8e,0x8dd95,0x30)]:
  print(cpu(p),'P',hex(flags));ns['disasm'](p,end,flags)
for p,v in inv.items():
 v['homonymes']=[x['id'] for x in a if v['english'] and x['english'].strip()==v['english'].strip()]
 v['variantes']=[x['id'] for q,x in inv.items() if q!=p and v['english'] and x['english'].strip()==v['english'].strip()][:30]
 if v['classe']=='confirmé':assert not v['catalogue'] and not any(cover[p:p+v['length']])
 if v['classe']=='non résolu' and v['catalogue'] and p not in [0x61ab6,0x1a53ba,0x1b538c]:v.update(classe='probable',validation='déjà indexé')
 if not v['length']:v['fenetre']=e[p:p+24].hex()
 if v['classe']=='non résolu' and 'lz' in v:v['validation']='tester décompression '+v['lz']
 if v['classe']=='confirmé' and p in (0x878a1,0x279b0,0x27cb0,0xb3988,0xa403c,0xa6b9a):v['divergence']=True
# Occurrences littérales non qualifiées, jamais assimilées à un appel.
for p,v in inv.items():
 if v['classe']!='confirmé':continue
 v['occurrences24']={}
 for a0 in (p,p-1,p-2):
  pat=t.pc_to_cpu(a0).to_bytes(3,'little')
  v['occurrences24'][hx(a0)]=[hx(h.start()) for h in re.finditer(re.escape(pat),e)]
 v['confiance']='nature textuelle forte, déclencheur non vérifié'
 if v['type']=='combat':
  v['preuve']='AA:875D et 84:F78C, enregistrement +3 banque 84, index commun JP'
  v['ids_combat']=[row[1][:2] for row in battle if row[2]==hx(p)]
for v in inv.values():v.setdefault('confiance',v['classe'])
save('inventaire',[inv[p] for p in sorted(inv)])
for k,g in [('absents','confirmé'),('faux','faux positif'),('probables','probable'),('ouverts','non résolu')]:
 rows=[inv[p] for p in sorted(inv) if inv[p]['classe']==g]
 with (out/(k+'.tsv')).open('w',encoding='utf-8-sig') as f:
  fields='id cpu type english japanese catalogue validation'.split()
  print(*fields,sep='\t',file=f)
  for v in rows:print(*(str(v[s]).replace('\n',' / ').replace('\t',' ') for s in fields),sep='\t',file=f)
flags={'D029BA2':'Rire JP, plainte FR','D05E425':'愛 amour, jambe en FR','D1AF951':'Attente JP, arrivée massive FR','D1AF9AC':'Attente JP, provenance FR','D09E046':'Question FR achevée avant le fragment 09E076, vérifier en jeu','D2DB3C7':'Revoir le statut, usage LZ attesté'}
save('corrections',[dict(v,motif=flags[v['id']]) for v in existing if v['id'] in flags])
stats=dict(classes=collections.Counter(v['classe'] for v in inv.values()),hors_catalogue=collections.Counter(v['classe'] for v in inv.values() if not v['catalogue']),tables=len(tables),series=collections.Counter(x[0]+str(x[1]) for x in runs),lz=collections.Counter(x['lang'] for x in lz),lz46=sum('lz' in inv[x['offset']] for x in hist['remaining_candidates']),descripteurs=sum(map(len,desc.values())),arrays=sum(bool(x) for x in desc.values()),references=len(d.refs),glyphes=len(plus),remplacements=sum(len(re.findall('<J:...>',x.get('japanese','')))-len(re.findall('<J:...>',x['jp_relecture'])) for x in existing),distincts=len(set(v['english'].strip() for v in inv.values() if v['classe']=='confirmé')),catalogue=len(a),pc_catalogue=len(catalog),manifest=len(set(m['offsets'])),total=len(inv))
save('bilan',stats);print(stats)

