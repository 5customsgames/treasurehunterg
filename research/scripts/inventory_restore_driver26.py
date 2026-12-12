from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');needle="if 'inventory_both' in sys.argv:";block='''if 'inventory_to_config' in sys.argv or 'inventory_to_custom' in sys.argv:
 gate=int(sys.argv[5]);custom='inventory_to_custom' in sys.argv
 extra=" or (t>=840 and t<844) or (t>=900 and t<904)" if custom else ""
 right="t>=960 and t<964" if custom else "false"
 confirm=" or (t>=1020 and t<1024)" if custom else ""
 script=script.replace('emu.setInput(buttons,0)',f"if frame>={gate} then for key,_ in pairs(buttons) do buttons[key]=false end;local t=frame-{gate};buttons.x=t<2;buttons.a=(t>=120 and t<124) or (t>=240 and t<244) or (t>=720 and t<724){confirm};buttons.b=(t>=360 and t<364) or (t>=480 and t<484);buttons.down=(t>=600 and t<604) or (t>=660 and t<664){extra};buttons.right={right} end;emu.setInput(buttons,0)")
''';assert needle in s;s=s.replace(needle,block+needle);p.write_text(s,encoding='utf-8')
