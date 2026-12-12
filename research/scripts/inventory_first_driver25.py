from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');needle="if 'font_buffer_trace' in sys.argv:";block='''for option in sys.argv[9:]:
 if option.startswith('inventory_first_'):
  item=int(option.removeprefix('inventory_first_'),16)
  if not 1<=item<=138:raise ValueError('Inventory diagnostic item id out of range')
  script=script.replace('local items={0x02,',f'local items={{0x{item:02x},')
''';assert needle in s;s=s.replace(needle,block+needle);p.write_text(s,encoding='utf-8')
