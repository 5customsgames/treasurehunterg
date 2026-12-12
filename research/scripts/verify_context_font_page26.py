import json,sys
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
f=bytes.fromhex(json.loads(Path('work/inventory_variant_all26.json').read_text(encoding='utf-8'))['font_hex']);r=Path('work/treasure_hunter_fr_alpha24_candidate.sfc').read_bytes();base,_=decompress(r,0x2f89be)
for name,source in [('alpha26_switch_battle_frog_final',f),('alpha26_switch_world_potion_final',f),('alpha26_switch_to_custom_final',base)]:
 v=Path('work/emulation',name,'snesVideoRam.bin').read_bytes();conv=bytes(x|(~source[i+1]&255) if i%2==0 else x for i,x in enumerate(source));print(name,'rawdiff',sum(a!=b for a,b in zip(v[0xe000:0xf000],source)),'convdiff',sum(a!=b for a,b in zip(v[0xe000:0xf000],conv)))
