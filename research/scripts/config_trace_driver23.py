from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');needle="if len(sys.argv)>9 and sys.argv[9] in ('title_up','title_down'):";block='''if 'config_trace' in sys.argv:
 script=script.replace('local seen={}',r"""local seen={}
local configlog=assert(io.open(root..'config_writes.tsv','w'))
emu.addMemoryCallback(function(address,value)
 if frame<24000 then return end
 local st=emu.getState()
 configlog:write(string.format('%d %06X %02X PC%06X A%04X X%04X Y%04X D%04X\\n',frame,address,value,st['cpu.pc'],st['cpu.a'],st['cpu.x'],st['cpu.y'],st['cpu.d']));configlog:flush()
end,emu.callbackType.write,0xd940,0xdb40,emu.cpuType.snes,emu.memType.snesWorkRam)
""")
''';assert needle in s;s=s.replace(needle,block+needle);p.write_text(s,encoding='utf-8')
