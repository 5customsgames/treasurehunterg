import json
from pathlib import Path
from thg_lz import compress,decompress
v=json.loads(Path('work/native_lz_verified.json').read_text());rom=Path('work/roms/en.sfc').read_bytes();results=[]
for e in v['matches']:
 cpu=int(e['source'],16);pc=(cpu>>16&127)*32768+(cpu&32767);raw,n=decompress(rom,pc);packed=compress(raw);assert decompress(packed)==(raw,len(packed));assert len(raw)==e['output_bytes'];results.append({'source':e['source'],'original_bytes':n,'repacked_bytes':len(packed),'decoded_bytes':len(raw)})
Path('work/native_lz_recompression_verified.json').write_text(json.dumps(results,indent=2)+'\n');print(results)
