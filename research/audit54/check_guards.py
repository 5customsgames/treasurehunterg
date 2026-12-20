"""Negative validation controls for Alpha54 source and field guards."""
import json
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
TOOL=Path('outputs/treasure_hunter_fr')
sys.path.insert(0,str(TOOL))
import thg_codec as c
import thg_audit49 as a
import thg_project as p
e=c.load_rom(sys.argv[1])[1]
font=p.french_font(e)
ds=json.loads((HERE.parent/'audit53/translations_fr.json').read_bytes())|json.loads((HERE/'translations_fr.json').read_bytes())
rs={r['id']:r for r in a.sources(e)}
rejected=0
def reject(operation,label):
    global rejected
    try:operation()
    except ValueError:rejected+=1
    else:raise AssertionError(label)
for i,r in rs.items():
    candidates=[ds[i]+'X'*300]
    if r['controls']:candidates.append(ds[i].replace(r['controls'][0],'',1))
    for text in candidates:
        reject(lambda:p.validate_asset(dict(r,french=text),e,font),i)
for i in a.NUMERIC54:
    reject(lambda:p.validate_asset(dict(rs[i],french='2<F8:00>1<F8:00>3'),e,font),i)
for i in a.LAYOUT54:
    reject(lambda:p.validate_asset(dict(rs[i],french='Heu?'),e,font),i)
guards=json.loads((TOOL/'audit_windows54.json').read_bytes())
for i in guards:
    for loc in (rs[i]['offset']-1,rs[i]['offset']+rs[i]['length']-1):
        changed=bytearray(e);changed[loc]^=1
        reject(lambda:a.sources(changed),i)
if rejected!=257:raise ValueError('Comptage inattendu')
print('Rejets contrôlés',rejected)
