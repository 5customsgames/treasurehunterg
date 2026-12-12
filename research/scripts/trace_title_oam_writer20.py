from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');anchor="lua=out/'run.lua';lua.write_text(script)";assert anchor in s
s=s.replace(anchor,'''if len(sys.argv)>8 and sys.argv[8]=='title_oam_trace':
 script=script.replace('emu.setInput(buttons,0)', 'if frame>=1800 then buttons.start=false;buttons.a=false end\\n emu.setInput(buttons,0)')
 script=script.replace('local seen={}',r"""local seen={}
local ol=assert(io.open(root..'oam_writes.tsv','w'));local count=0
emu.addMemoryCallback(function(address,value)
 if frame<1700 or frame>2200 or count>=120 then return end
 count=count+1;local st=emu.getState()
 if count==1 then for k,v in pairs(st) do if string.find(k,'cpu') then ol:write(k..'='..tostring(v)..'\\n') end end end
 ol:write(string.format('%d %06X %02X PC%06X A%04X X%04X Y%04X D%04X\\n',frame,address,value,st['cpu.pc'],st['cpu.a'],st['cpu.x'],st['cpu.y'],st['cpu.d']))
 if count==1 then for i=0,127 do ol:write(string.format('%02X',read(i))) end;ol:write('\\n') end
 ol:flush()
end,emu.callbackType.write,0x218,0x227,emu.cpuType.snes,emu.memType.snesWorkRam)
""")
 script=script.replace('f:close();state:close()', 'f:close();state:close();ol:close()')
'''+anchor);p.write_text(s,encoding='utf-8')
