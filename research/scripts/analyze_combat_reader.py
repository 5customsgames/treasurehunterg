import json,hashlib
from pathlib import Path
r=Path('work/roms/en.sfc').read_bytes()
assert r[0x147e5:0x147e9]==bytes.fromhex('c900f038')
assert r[0x1486c:0x14878]==bytes.fromhex('a965852fa9f58530a9858531')
assert r[0x14878:0x14887]==bytes.fromhex('adb418297f3ac2300aa8b72f8dc118')
assert r[0x14899:0x1489d]==bytes.fromhex('220de384')
assert r[0x1490d:0x14915]==bytes.fromhex('0000002e20040000')
report={'source_sha256':hashlib.sha256(r).hexdigest(),'entry':'82:C7E5','selection':{'input':'A,1-based;0 closes message','storage':'WRAM18B4','table':'85:F565','index':'(18B4&7F)-1, multiplied by2','pointer_load':'82:C882 LDA[2F],Y into18C1;bank85 into18C3'},'render':{'call':'82:C899 JSL84:E30D','bitmap':'WRAM7E3C00, cleared with length0400 before rendering','coordinates':'18C9=0,18CA=12 viaDFFFC1;12 is y position, not frame type','transfer':'80:B836 after reader'},'window':{'task_entry':'82:C8BA','definition':'82:C90D bytes0000002E20040000','creation':'82:C915 delegates80:B8C6','lifetime':'78h countdown through06EB,Y;A/button condition can dismiss','close':'82:C95E resets18B4/18BA state and task','confidence':'Native code inspected; field meaning of all window descriptor bytes not fully resolved.'},'diagnostic_requirements':['Use full entry82C7E5 with valid thread system; do not jump intoC86C expecting balanced stack.','For update without creating a task, entry18B4 must already hold a different nonzero message and18B5 be valid.','Original combat rectangle/trigger still not runtime-observed.'],'scope':'Static native call-chain evidence, not proof of actual combat rendering.'}
Path('work/combat_reader_analysis_alpha18.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');print('PASS native consumer, selector and frame descriptor bytes verified')
