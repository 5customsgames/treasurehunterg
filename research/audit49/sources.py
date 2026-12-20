"""Generate editor source records without rewriting the editorial project."""
import json
from pathlib import Path
out=Path('outputs/treasure_hunter_fr')
read=lambda p:json.loads(Path(p).read_bytes())
verified={x['id']:x for x in read('research/audit48/combats.json')}
rows=[]
for x in read('research/audit47/inventaire.json'):
    if x['classe']!='confirmé' or x['catalogue']:continue
    battle=x['id'] in verified
    choice=x['type']=='choix F8:00'
    category='battle_objectives' if battle else 'event_choices' if choice else 'audit_events'
    count=x['english'].count('<F8:00>')+1
    subject=('Combats '+', '.join(sorted(set(x['ids_combat']))).upper() if battle else
             f'{count} réponses' if choice else x['type'])
    note=('Affichage EN vérifié sous sélection contrôlée. Les combats liés partagent cette consigne.' if battle else
          'Séparer les réponses par <F8:00> et conserver leur ordre. Alignement JP et déclenchement à vérifier.' if choice else
          'Source statique. Prendre des notes ici avant validation du mode d’écriture.')
    rows.append(dict(id=x['id'],family='audit49',category=category,kind='message',
        offset=x['offset'],length=x['length'],raw_hex=x['raw_hex'],english=x['english'],
        references=x['references'],controls=x['commandes'],japanese=x['japanese'],
        jp_raw_hex=x['jp_raw_hex'],jp_alignment='record_pointer' if battle else 'same_offset_candidate',
        subject=subject,confidence='observed' if battle else 'candidate',
        build_support='battle_table' if battle else 'choice_stream' if choice else 'inspection',
        active=battle or choice,french='',status='todo',note=note))
assert len(rows)==len({x['id'] for x in rows})==113
(out/'audit_sources49.json').write_bytes((json.dumps(rows,ensure_ascii=False,indent=2)+'\n').replace('\n','\r\n').encode())
