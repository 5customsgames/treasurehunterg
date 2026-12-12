from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');needle="for option in sys.argv[9:]:";block='''if any(option in sys.argv for option in ('world_up','world_down','world_left','world_right')):
 direction=next(option.removeprefix('world_') for option in sys.argv if option in ('world_up','world_down','world_left','world_right'))
 script=script.replace('emu.setInput(buttons,0)',f"for key,_ in pairs(buttons) do buttons[key]=false end;local active=(read(0x7e18c0)&1)~=0;buttons.a=active and frame%30<4;buttons.{direction}=not active;emu.setInput(buttons,0)")
 script=script.replace('local seen={}',r"""local seen={}
local ending_saved=false
emu.addMemoryCallback(function()
 if frame>=ENDSAVE and not ending_saved then
  ending_saved=true;local f=assert(io.open(root..'route.state','wb'));f:write(emu.createSavestate());f:close()
  local g=assert(io.open(root..'route_frame.txt','w'));g:write(tostring(frame));g:close()
 end
end,emu.callbackType.exec,0x00ff77)
""".replace('ENDSAVE',str(frames-20)))
''';assert needle in s;s=s.replace(needle,block+needle);p.write_text(s,encoding='utf-8')
