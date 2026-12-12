from pathlib import Path
import json,sys
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
r=Path('work/treasure_hunter_fr_alpha27_candidate.sfc').read_bytes();report=json.loads(Path('work/treasure_hunter_fr_alpha27_candidate.build.json').read_text());d=report['inventory_command_details'];v=Path('work/emulation/alpha27_compiled_battle_frog/snesVideoRam.bin').read_bytes()
print('addresses', [hex(x) for x in d['data_addresses']]);print('desc',[hex(x) for x in d['descriptors']]);print('hooks',d['hooks'])
for i,address in enumerate(d['data_addresses']):print(i,sum(a!=b for a,b in zip(v[0xe000:0xf000],r[address:address+4096])))
p=json.loads(Path('outputs/treasure_hunter_fr/projet_fr.json').read_text(encoding='utf-8'));print([(x['id'],x['french']) for x in p['assets'] if x['family']=='inventory_commands'])
print('trace',Path('work/emulation/alpha27_compiled_battle_frog/inventory_exit_dp.jsonl').read_text())
