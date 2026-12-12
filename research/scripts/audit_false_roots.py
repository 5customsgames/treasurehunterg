import json,shutil,hashlib
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');f=r/'projet_fr.json';p=json.loads(f.read_text(encoding='utf-8'));shutil.copyfile(f,'work/projet_fr_before_root_audit.json')
e=next(e for e in p['entries'] if e['id']=='D02F61B');assert not e['french'] and e['raw_hex'].startswith('343932')
rom=Path('work/roms/en.sfc').read_bytes();assert rom[0x2f619:0x2f61b]==bytes.fromhex('fb0f')
p['entries']=[x for x in p['entries'] if x['id']!=e['id']];f.write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
f=r/'dialog_source_roots.json';m=json.loads(f.read_text(encoding='utf-8'));assert e['offset'] in m['offsets'];m['offsets'].remove(e['offset']);m.setdefault('rejected_roots',[]).append({'offset':e['offset'],'reason':'Dictionary index 0F inside FB:0F at 02F619, not event byte. Parent status stream starts 02F613, ends 02F625: <F8:0E> is dreaming of delusion.'});f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
evidence={'source_sha256':hashlib.sha256(rom).hexdigest(),'rejected':[m['rejected_roots'][-1]],'unresolved':[{'id':i,'reason':'Garbled decode, no JP alignment; packed data suspected but not proven. Kept candidate, not translated.'} for i in ['D2F828E','D2F858C','D2F8C9E']],'new_text_family_to_extract':{'offset':0x2f613,'text':'<F8:0E> is dreaming of delusion.','kind':'status message, not event dialogue','action':'Locate status pointer table and render routine before insertion.'}}
Path('work/source_root_audit_alpha17.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('1 false event removed; all French fields preserved; status text family located.')
