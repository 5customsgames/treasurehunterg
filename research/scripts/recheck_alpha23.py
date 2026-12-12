from pathlib import Path
assert Path('work/recheck_alpha23.sfc').read_bytes()==Path('work/treasure_hunter_fr_alpha23_candidate.sfc').read_bytes()
assert Path('work/recheck_alpha23.ips').read_bytes()==Path('work/treasure_hunter_fr_alpha23_candidate.ips').read_bytes()
print('PASS source-reservation fix preserves exact native-tested ROM')
