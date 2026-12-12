from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');needle="if 'config_trace' in sys.argv:";block='''if 'config_custom' in sys.argv:
 script=script.replace("if menu_sent_at then local t=frame-menu_sent_at; buttons.down=(t>=60 and t<64) or (t>=90 and t<94) end", "if menu_sent_at then local t=frame-menu_sent_at; buttons.down=(t>=60 and t<64) or (t>=90 and t<94) or (t>=240 and t<244) or (t>=300 and t<304); buttons.right=t>=360 and t<364; buttons.a=buttons.a or (t>=420 and t<424) end")
if 'config_toggle' in sys.argv:
 script=script.replace("if menu_sent_at then local t=frame-menu_sent_at; buttons.down=(t>=60 and t<64) or (t>=90 and t<94) end", "if menu_sent_at then local t=frame-menu_sent_at; buttons.down=(t>=60 and t<64) or (t>=90 and t<94) or (t>=300 and t<304) or (t>=420 and t<424) or (t>=540 and t<544); buttons.right=(t>=240 and t<244) or (t>=360 and t<364) or (t>=480 and t<484) or (t>=600 and t<604) end")
''';assert needle in s;s=s.replace(needle,block+needle);p.write_text(s,encoding='utf-8')
