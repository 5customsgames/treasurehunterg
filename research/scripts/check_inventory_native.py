import csv,json,hashlib
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def read(run,frame):return next(x for x in csv.DictReader((Path('work/emulation')/run/'inventory_trace.tsv').open(),delimiter='\t') if int(x['frame'])==frame)
a=read('alpha06_use_final',22300);b=read('alpha06_use_final',22700)
assert a['count']==b['count']=='8' and a['items']==b['items']
assert a['flags']=='00'*20 and b['flags']=='80'+'00'*19
c=read('alpha06_give_final',22300);d=read('alpha06_give_final',22700)
assert c['count']=='8' and d['count']=='7' and d['items'].startswith('52536165707278')
assert c['blue_count']=='1' and d['blue_count']=='2' and c['blue_items'].startswith('01') and d['blue_items'].startswith('0102')
report=dict(version='alpha06',source_evidence=dict(native_add_item_entry='82:E475',native_specific_bag_entry='82:E4A7',bag_offsets_table_pc='015B6E',bag_counts='7E1C30..7E1C34',item_array='7E1C36',item_flags='7E1CAE'),fixture='Eight items seeded only in diagnostic WRAM, using the native bag layout; not natural acquisition.',checks=['Eight French names and descriptions displayed while scrolling the real item menu','USE equips the dagger: item list unchanged, first status flag changes 00 to 80','HAND gives the dagger: Red count 8 to 7, Blue count 1 to 2, same item ID 02 transferred','HAND target prompt translated as Donner à Blue. L/R : pivoter.'],use_before=a,use_after=b,give_before=c,give_after=d,traces_sha256={run:sha(Path('work/emulation')/run/'inventory_trace.tsv') for run in ['alpha06_scan_final','alpha06_use_final','alpha06_give_final']},limitations='Only these eight seeded items and two actions verified. This is not a full inventory/ability-menu or save-game compatibility validation.')
(r/'verification_inventaire.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('PASS USE equips; HAND gives; distinct native outcomes verified')
