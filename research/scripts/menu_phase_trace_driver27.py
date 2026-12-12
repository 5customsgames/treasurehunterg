from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');needle="if 'mainmenu_selection_trace' in sys.argv:";block='''if 'menu_phase_trace' in sys.argv:
 script=script.replace('local seen={}',"local seen={}\\nlocal phase=assert(io.open(root..'menu_phase.tsv','w'));local lastphase=''")
 script=script.replace('frame=frame+1',r"""frame=frame+1
 if frame>=24000 then
  local p=read(0x7e1883)|(read(0x7e1884)<<8)
  local key=string.format('%04X %02X %02X %02X %02X %02X',p,read(0x7e1880),read(0x7e189c),read(0x7e18a5),read(0x7e18ba),read(0x7e18c0))
  if key~=lastphase then phase:write(tostring(frame)..' '..key..'\\n');phase:flush();lastphase=key end
 end
""")
''';assert needle in s;s=s.replace(needle,block+needle);p.write_text(s,encoding='utf-8')
