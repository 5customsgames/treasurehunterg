from pathlib import Path
import json
r=Path('work/treasure_hunter_fr_alpha27_candidate.sfc').read_bytes();d=json.loads(Path('work/treasure_hunter_fr_alpha27_candidate.build.json').read_text())['inventory_command_details']
for p in d['descriptors']:print(hex(p),r[p:p+11].hex(' '))
for h in d['hooks'][:1]:
 p=(h['body_cpu']>>16&127)*32768+(h['body_cpu']&32767);print('helper',hex(p),r[p:p+h['bytes']].hex(' '))
