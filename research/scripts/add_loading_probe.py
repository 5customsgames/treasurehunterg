from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');anchor="if len(sys.argv)>4 and sys.argv[4] in ('f818_probe','f818_wide'):";assert anchor in s
s=s.replace(anchor,"""if len(sys.argv)>4 and sys.argv[4]=='load_title':
 script=script.replace('emu.setInput(buttons,0)', 'if frame>=1800 then buttons.start=false;buttons.down=frame>=1850 and frame<1854;buttons.a=frame>=1900 and frame<1904 end\\n emu.setInput(buttons,0)')
"""+anchor);p.write_text(s,encoding='utf-8')
