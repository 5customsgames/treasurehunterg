from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');needle="if 'battle_font_trace' in sys.argv:";block='''if 'battle_menu_hold' in sys.argv:
 gate=int(sys.argv[5])
 script=script.replace('emu.setInput(buttons,0)',f"if frame>={gate} then buttons.a=false;buttons.b=false;buttons.x=frame>={gate} and frame<{gate+2} end;emu.setInput(buttons,0)")
 script=script.replace('frame%100==0','frame%10==0')
''';assert needle in s;s=s.replace(needle,block+needle);p.write_text(s,encoding='utf-8')
