import json,hashlib,zipfile
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert (r/'treasure_hunter_fr_alpha17.ips').read_bytes()==Path('work/package_alpha17_rebuilt.ips').read_bytes()
assert Path('work/treasure_hunter_fr_alpha17_candidate.sfc').read_bytes()==Path('work/package_alpha17_rebuilt.sfc').read_bytes()
f=Path('work/package_check_alpha17');m=json.loads((f/'manifest_files.json').read_text());assert all(sha(f/name)==value for name,value in m.items())
with zipfile.ZipFile(r/'Atelier_Treasure_Hunter_FR_alpha17.zip') as z:assert not any(n.lower().endswith(('.sfc','.smc')) for n in z.namelist())
report=dict(version='alpha17',checks=['Every manifest hash matches extracted package','Extracted toolkit reproduces published IPS byte-for-byte','Extracted toolkit reproduces tested ROM byte-for-byte','No ROM is distributed'],zip_sha256=sha(r/'Atelier_Treasure_Hunter_FR_alpha17.zip'),patch_sha256=sha(r/'treasure_hunter_fr_alpha17.ips'),built_rom_sha256=sha(Path('work/package_alpha17_rebuilt.sfc')))
(r/'verification_paquet_alpha17.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print('PASS alpha17 package reproduction, manifest hashes and ROM exclusion')








