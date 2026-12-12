from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');needle="if 'inventory_dp_trace' in sys.argv:";block='''if 'mainmenu_selection_trace' in sys.argv:
 script=script.replace('local seen={}',r"""local seen={}
local mt=assert(io.open(root..'mainmenu_selection.tsv','w'))
emu.addMemoryCallback(function()
 mt:write(string.format('%d %02X %02X\\n',frame,read(0x7e1800),read(0x7e189c)));mt:flush()
end,emu.callbackType.exec,0x828d68)
""")
''';assert needle in s;s=s.replace(needle,block+needle);p.write_text(s,encoding='utf-8')
