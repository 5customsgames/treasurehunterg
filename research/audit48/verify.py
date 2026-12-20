import json, hashlib, csv
from pathlib import Path
from PIL import Image,ImageDraw
out=Path(__file__).resolve().parent
items=[x for x in json.loads((out.parent/'audit47/inventaire.json').read_bytes()) if x['type']=='combat']
groups=[['base']]+[sorted(set(x['ids_combat'])) for x in items]
page=Image.new('RGB',(3*276,9*94),'#132136')
draw=ImageDraw.Draw(page)
signatures=set()
with (out/'controle.tsv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,delimiter='\t')
 w.writerow(['ID combat','CPU','EN','JP','capture','SHA256 pixels fenêtre'])
 for n,ids in enumerate(groups):
  crops=set()
  for k in ids:
   rec=json.loads((out/(k+'.json')).read_bytes())
   path=out/(k+'.png')
   assert hashlib.sha256(path.read_bytes()).hexdigest()==rec['png']
   im=Image.open(path).convert('RGB')
   assert im.size==(256,239),im.size
   crop=im.crop((0,154,256,212))
   sig=hashlib.sha256(crop.tobytes()).hexdigest()
   crops.add(sig)
   w.writerow([k,rec['expected'],rec['english'].replace('\n',' / '),(rec['japanese'] or '').replace('\n',' / '),path.name,sig])
  assert len(crops)==1
  signatures.update(crops)
  x=10+n%3*276;y=6+n//3*94
  draw.text((x,y),rec['expected']+'   '+' '.join(ids).upper(),fill='#68ded0')
  page.paste(crop,(x,y+18))
print(sum(map(len,groups)),len(groups),len(signatures))
page.save(out/'planche.png')

assert len(signatures)==27 and sum(map(len,groups))==36
for item,ids in zip(items,groups[1:]):
 item['validation']='affichage EN Mesen sous sélection contrôlée, rencontre naturelle à vérifier'
 item['captures']=[k+'.png' for k in ids]
 for k in ids:
  rec=json.loads((out/(k+'.json')).read_bytes())
  assert rec['exit']==0 and rec['expected']==item['cpu']
  assert rec['trace']==['A48 51930 load 51940','A48 52248 battle 0A','A48 52248 selected '+k.upper()+' '+item['cpu'][2:],'A48 52248 render 0A '+item['cpu'],'A48 52248 read '+item['cpu']+' F8','A48 52398 end']
(out/'combats.json').write_text(json.dumps(items,ensure_ascii=False,indent=2),encoding='utf8')
