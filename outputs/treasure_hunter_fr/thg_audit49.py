"""Optional source extension. The original project is never migrated on disk at startup."""
import hashlib
import json
from pathlib import Path
from thg_codec import Decoder, encode, special_tokens, SOURCE_SHA256

LABELS={'battle_objectives':'Consignes de combat','event_choices':'Choix événementiels',
        'audit_events':'Événements à vérifier','event_windows':'Fenêtres événementielles'}
DIGEST='b9f565f99bc3a091af018810ab7cf2c81447e4163bcd154fd28ec614e711acc3'
DIGEST54='68f8a8b19dc7eaf84e51151d123902e722339283306a7f99de363dcf9213a824'
LAYOUT54={'D029426','D02945E'}
NUMERIC54={'D0F39F2','D0F3A0B'}

def numeric_passthrough(row):
    return row['id'] in NUMERIC54 and row.get('french')==row['english']


def sources(rom=None):
    data=Path(__file__).with_name('audit_sources49.json').read_bytes()
    if hashlib.sha256(data).hexdigest()!=DIGEST:
        raise ValueError('Sources Alpha49 modifiées ou incompatibles.')
    rows=json.loads(data)
    extra=Path(__file__).with_name('audit_choices50.json').read_bytes()
    if hashlib.sha256(extra).hexdigest()!='5877836ba264104680f80cb235960a8e7e80db835b6b3b5c5b245f0af654c7e3':
        raise ValueError('Sources Alpha50 modifiées ou incompatibles.')
    rows.extend(json.loads(extra))
    windows = Path(__file__).with_name('audit_windows51.json').read_bytes()
    if hashlib.sha256(windows).hexdigest() != '6916d822b0e76c27118d7a021754d22b405d473127a584c2670b13ada6ee37cb':
        raise ValueError('Sources Alpha51 modifiées ou incompatibles.')
    headers = json.loads(windows)
    extra54=Path(__file__).with_name('audit_windows54.json').read_bytes()
    if hashlib.sha256(extra54).hexdigest()!=DIGEST54:
        raise ValueError('Sources Alpha54 modifiées ou incompatibles.')
    guards54=json.loads(extra54)
    for row in rows:
        row.update(record_id=None,game_id=None,pointer_offset=None)
        if row['id'] in headers:
            row.update(category='event_windows', build_support='event_inline', active=True,
                       note='Écriture dans la place d’origine. Affichage à vérifier dans Mesen.')
        if row['id'] in guards54:
            if row['active'] or row['length']!=guards54[row['id']]['length']:
                raise ValueError('Source Alpha54 incompatible '+row['id'])
            row.update(category='event_windows', build_support='event_inline', active=True,
                       note='Écriture bornée FE/FF Alpha54. Affichage et sémantique du script à vérifier.')
    if rom is not None:
        for row in rows:
            p=row['offset']
            header = headers.get(row['id'])
            if header and rom[p-5:p].hex() != header:
                raise ValueError('En-tête événementiel incompatible '+row['id'])
            guard=guards54.get(row['id'])
            if guard and (rom[p-5:p].hex()!=guard['header_en'] or
                          rom[p+row['length']-1:p+row['length']+3].hex()!=guard['tail']):
                raise ValueError('Bornes Alpha54 incompatibles '+row['id'])
            if row['category']=='event_choices':
                q=p+row['length']-1
                if (rom[p-2:p]!=b'\x0e\x81' or rom[q:q+3]!=b'\xfe\x3b\x01'
                    or (rom[q+3]&127)!=row['english'].count('<F8:00>')+1):
                    raise ValueError('Structure de choix incompatible '+row['id'])
            if rom[p:p+row['length']].hex()!=row['raw_hex']:
                raise ValueError('Signature incompatible '+row['id'])
    return rows

def attach(project):
    if project.get('source_sha256')!=SOURCE_SHA256:return
    assets=project.setdefault('assets',[])
    by_id={x['id']:x for x in project['entries']+assets}
    missing=[]
    upgrades=[]
    for row in sources():
        old=by_id.get(row['id'])
        if old is None:
            missing.append(row)
        elif row['build_support']=='event_inline' and old.get('build_support')=='inspection':
            previous = dict(row, category='audit_events', build_support='inspection', active=False)
            if any(old.get(k)!=previous[k] for k in previous if k not in ('status','note','french')):
                raise ValueError('Conflit de source '+row['id'])
            upgrades.append(old)
        elif any(old.get(k)!=row[k] for k in row if k not in ('status','note','french')):
            raise ValueError('Conflit de source '+row['id'])
    for old in upgrades:
        old.update(category='event_windows', build_support='event_inline', active=True)
    assets.extend(missing)
    for k,label in LABELS.items():
        project.setdefault('categories',{}).setdefault(k,dict(label=label,extraction='partial'))

def validate(row,rom,font,widths):
    text=row['french']
    if not row['active']:raise ValueError('Source en consultation uniquement.')
    if special_tokens(row['english'])!=special_tokens(text):
        raise ValueError('Conserver toutes les commandes et leur ordre.')
    if row['id'] in NUMERIC54 and text!=row['english']:
        raise ValueError('Code numérique : conserver les trois indices et les chiffres.')
    if row['id'] in LAYOUT54:
        # The two original layouts contain a dictionary suffix at a different index.
        # Keep every position and reference, changing only the 4 literal glyphs.
        source=bytes.fromhex(row['raw_hex'])
        p=row['offset']
        if rom[p:p+len(source)]!=source or source.count(encode('Huh?'))!=1:
            raise ValueError('Signature de disposition incompatible.')
        candidate=row['english'].replace('Huh?','Heu?')
        if text not in (row['english'],candidate):
            raise ValueError('Disposition fixe : conserver les espaces et la suite de glyphes.')
        raw=source[:-1] if text==row['english'] else source[:-1].replace(encode('Huh?'),encode('Heu?'))
        if Decoder(rom).decode(0,raw=raw+source[-1:])['text']!=text:
            raise ValueError('Décodage de la disposition incompatible.')
        measured=widths(encode(text),rom,font)
        if len(measured)!=1 or measured[0]>216 or len(raw)!=row['length']-1:
            raise ValueError('Disposition fixe hors limites.')
        return raw,measured
    raw=encode(text)
    if len(raw)>240 or any(b in (254,255) for b in raw):
        raise ValueError('Maximum 240 octets, sans terminateur.')
    if row['category']=='event_choices':
        parts=text.split('<F8:00>')
        if len(parts)!=row['english'].count('<F8:00>')+1 or any(not p.strip() or '\n' in p for p in parts):
            raise ValueError('Conserver chaque réponse sur une ligne non vide.')
        measured=[widths(encode(p),rom,font)[0] for p in parts]
        if max(measured)>96:raise ValueError('Réponse trop longue pour la limite provisoire de 96 px.')
    elif row['build_support']=='event_inline':
        capacity = row['length']-1
        if not text.strip() or len(raw)>capacity:
            raise ValueError(f'La fenêtre dispose de {capacity} octets avant le terminateur.')
        measured=widths(raw,rom,font)
        padded=widths(raw.ljust(capacity,b'\x11'),rom,font)
        if len(measured)>row['english'].count('\n')+1 or any(w>216 for w in padded):
            raise ValueError('Conserver le nombre de lignes d’origine au maximum, 216 px par ligne.')
    else:
        if not text.startswith('<F8:1E>') or any(not p.strip() for p in text[7:].split('\n')):
            raise ValueError('Conserver <F8:1E> au début et remplir chaque ligne.')
        measured=widths(raw,rom,font)
        if len(measured)>2 or max(measured)>224:
            raise ValueError('Consigne limitée à deux lignes de 224 px.')
    return raw,measured

def battle_writes(rom,rows,compiled,allocator):
    """Reuse the original slot when possible. Relocate all aliases as one unit."""
    for row in rows:
        pc=row['offset']
        body=compiled[row['id']][0]+b'\xff'
        refs=[i for i in range(0x277d3,0x27893,5)
              if int.from_bytes(rom[i:i+2],'little')+0x18000==pc]
        if not refs or rom[pc:pc+row['length']].hex()!=row['raw_hex']:
            raise ValueError('Table de combat incompatible '+row['id'])
        # Use trailing FF padding only within the known announcement region.
        end=pc+len(body)
        padding=rom[pc+row['length']:end]
        fits=(end<=0x27e7c and not padding.strip(b'\xff')
              and not any(pc<a+n and end>a for a,n in allocator.regions)
              and not any(a!=pc and pc<b and end>a for a,b in allocator.reserved))
        if len(body)<=row['length'] or fits:
            allocator.reserved.append((pc,end))
            yield pc,body,row['id']
        else:
            target=allocator.allocate(len(body))
            if not 0x278a8<=target<target+len(body)<=0x27e7c:
                raise ValueError('Relocalisation de combat hors banque 84.')
            yield target,body,row['id']
            for i in refs:
                yield i,(target-0x18000).to_bytes(2,'little'),row['id']
