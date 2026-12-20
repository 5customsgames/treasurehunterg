"""Generate exact bilateral guards for the 39 formerly inspection-only sources."""
import argparse
import json
import sys
from pathlib import Path
TOOL=Path('outputs/treasure_hunter_fr')
sys.path.insert(0,str(TOOL))
import thg_codec as c

def manifest(en,jp):
    all_rows=json.loads((TOOL/'audit_sources49.json').read_bytes())+json.loads((TOOL/'audit_choices50.json').read_bytes())
    already=json.loads((TOOL/'audit_windows51.json').read_bytes())
    project=json.loads((TOOL/'projet_fr.json').read_bytes())
    catalogue=project['entries']+project['assets']+all_rows
    dec=c.Decoder(en)
    results={}
    for row in all_rows:
        if row['active'] or row['id'] in already:
            continue
        i=row['id'];p=row['offset'];n=row['length'];end=p+n-1
        if not (p>=5 and end+4<=len(jp) and en[p:end+1].hex()==row['raw_hex']
                and jp[p:end+1].hex()==row['jp_raw_hex']
                and dec.decode(p,limit=n)['length']==c.japanese_view(jp,p,limit=n)[1]==n
                and en[end] in (0xfe,0xff) and en[end:end+4]==jp[end:end+4]
                and dec.decode(p,limit=n)['text']==row['english']
                and not any(y['id']!=i and p-5<y['offset']+y['length']
                            and end+4>y['offset'] for y in catalogue)):
            raise ValueError('Signature ou chevauchement '+i)
        h_en=en[p-5:p].hex();h_jp=jp[p-5:p].hex()
        if h_en!=h_jp and (i,h_en,h_jp)!=('D05DC98','5b0004a10f','5b00049a0f'):
            raise ValueError('En-tête bilingue divergent '+i)
        results[i]={'header_en':h_en,'header_jp':h_jp,'tail':en[end:end+4].hex(),
                    'length':n}
    if len(results)!=39:
        raise ValueError('39 sources attendues')
    return results

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('english');parser.add_argument('japanese')
    args=parser.parse_args()
    result=manifest(c.load_rom(args.english)[1],c.load_rom(args.japanese,True)[1])
    path=TOOL/'audit_windows54.json'
    data=(json.dumps(result,indent=2)+'\n').encode()
    if path.exists() and path.read_bytes()!=data:
        raise ValueError('Manifest existant différent : comparer avant de remplacer')
    if not path.exists():path.write_bytes(data)
    print('39 fenêtres : bornes, signatures, absence de chevauchement, terminateurs FE/FF.')
