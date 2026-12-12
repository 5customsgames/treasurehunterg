import json,hashlib
from pathlib import Path
r=Path('work/emulation/alpha18_numeric_probe');assert (r/'complete.txt').read_text()=='3600';m=json.loads((r/'run_manifest.json').read_text());assert m['exit_code']==0
Path('work/numeric_native_verification_alpha18.json').write_text(json.dumps({'run_manifest':m,'entry':'C030.message','value':65535,'screenshot_sha256':hashlib.sha256((r/'frame03100.png').read_bytes()).hexdigest(),'observed':'Oukiii ! (PV : +65535), number and closing parenthesis fully visible on one line.','scope':'Redirected initial dialogue with WRAM value seeded; not real combat rectangle/index selector/transaction.'},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
