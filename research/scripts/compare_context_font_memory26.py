from pathlib import Path
for name in ['alpha26_switch_battle_frog_final','alpha26_switch_world_potion_final','alpha26_switch_to_custom_final']:
 print(name,(Path('work/emulation')/name/'inventory_dp_trace.jsonl').read_text())
a=Path('work/emulation/alpha26_switch_battle_frog_final/snesVideoRam.bin').read_bytes();b=Path('work/emulation/alpha26_battle_frog_control24/snesVideoRam.bin').read_bytes()
for lo,hi in [(0,0x8000),(0x8000,0xc000),(0xc000,0xe000),(0xe000,0xf000),(0xf000,0x10000)]:print(hex(lo),hex(hi),'diff',sum(x!=y for x,y in zip(a[lo:hi],b[lo:hi])))
