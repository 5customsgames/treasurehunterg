"""Isolated Mesen 2.1.1 test runner, files restricted to work/emulation."""
from pathlib import Path
import subprocess,sys
import hashlib,json
root=Path.cwd()
name=sys.argv[1] if len(sys.argv)>1 else 'intro'
rom=Path(sys.argv[2] if len(sys.argv)>2 else 'work/roms/en.sfc').resolve()
frames=int(sys.argv[3]) if len(sys.argv)>3 else 6000
out=root/'work/emulation'/name;out.mkdir(parents=True,exist_ok=True)
script=r'''
local root=ROOT
local f=assert(io.open(root.."trace.tsv","w"))
local state=assert(io.open(root.."inputs.txt","w"))
local frame=0
local function read(a) return emu.read(a,emu.memType.snesDebug) end
local seen={}
local function trace()
 local s=emu.getState()
 local ptr=read(0x50)|(read(0x51)<<8)|(read(0x52)<<16)
 local a=(ptr+(s["cpu.y"]&255))&0xffffff
 if not seen[a] then
  seen[a]=true
  local raw={}
  for i=0,79 do raw[#raw+1]=string.format("%02X",read((a+i)&0xffffff)) end
  f:write(string.format("%d\t%06X\t%06X\t%s\n",frame,a,ptr,table.concat(raw)))
 end
end
emu.addMemoryCallback(trace,emu.callbackType.exec,0x84e3b8)
local function capture(n)
 local size=emu.getScreenSize(); local pixels=emu.getScreenBuffer()
 local p=assert(io.open(root..string.format("frame%05d.ppm",n),"wb"))
 p:write("P6\n"..size.width.." "..size.height.."\n255\n")
 local rows={}
 for _,v in ipairs(pixels) do rows[#rows+1]=string.char((v>>16)&255,(v>>8)&255,v&255) end
 p:write(table.concat(rows));p:close()
end
emu.addEventCallback(function()
 local buttons={a=(frame>2500 and frame<3000 and frame%90<4),start=((frame>500 and frame<550) or (frame>1000 and frame<2500 and frame%300<4)),b=false,x=false,y=false,up=false,down=false,left=false,right=false,select=false,l=false,r=false}
 emu.setInput(buttons,0)
 if frame==1 then for k,v in pairs(emu.getInput(0)) do state:write(k.."="..tostring(v).."\n") end;state:flush() end
end,emu.eventType.inputPolled)
emu.addEventCallback(function()
 frame=frame+1
 if frame%600==0 or (frame>=3000 and frame%100==0) then capture(frame);f:flush() end
 if frame==FRAMES then
  f:close();state:close()
  local p=assert(io.open(root.."complete.txt","w"));p:write(tostring(frame));p:close()
  emu.stop(0)
 end
end,emu.eventType.endFrame)
'''.replace('ROOT',repr(out.as_posix()+'/')).replace('FRAMES',str(frames))
if len(sys.argv)>4 and sys.argv[4] in ('continue_title','new_title'):
 script=script.replace('emu.setInput(buttons,0)', 'if frame>=1800 then buttons.start=false;buttons.a=(frame>=1900 and frame<1904) or (frame>=2500 and frame<2504) end\n emu.setInput(buttons,0)')
 if sys.argv[4]=='new_title':
  script=script.replace('emu.setInput(buttons,0)', 'buttons.up=frame>=1850 and frame<1854; if frame>=2500 then buttons.a=false end\n emu.setInput(buttons,0)')
if len(sys.argv)>4 and sys.argv[4]=='load_title':
 script=script.replace('emu.setInput(buttons,0)', 'if frame>=1800 then buttons.start=false;buttons.down=frame>=1850 and frame<1854;buttons.a=frame>=1900 and frame<1904 end\n emu.setInput(buttons,0)')
if len(sys.argv)>4 and sys.argv[4] in ('f818_probe','f818_wide'):
 script=script.replace('emu.setInput(buttons,0)', 'if frame==2900 then emu.write(0x7e18df,0x61,emu.memType.snesDebug) end\n emu.setInput(buttons,0)')
 if sys.argv[4]=='f818_wide':script=script.replace('0x7e18df,0x61','0x7e18df,0x60')
if len(sys.argv)>4 and sys.argv[4]=='numeric_probe':
 script=script.replace('emu.setInput(buttons,0)', 'if frame==2900 then emu.write(0x7e192c,0xff,emu.memType.snesDebug); emu.write(0x7e192d,0xff,emu.memType.snesDebug) end\n emu.setInput(buttons,0)')
if len(sys.argv)>4 and sys.argv[4]=='combat_window':
 script=script.replace('local seen={}', 'local seen={}\nlocal window_armed=false\nlocal windowlog=assert(io.open(root.."window_state.tsv","w"))')
 script=script.replace('emu.setInput(buttons,0)', 'if frame>=14500 and not window_armed then window_armed=true; emu.write(0x7ffef0,1,emu.memType.snesDebug); emu.write(0x7e192c,0xff,emu.memType.snesDebug); emu.write(0x7e192d,0xff,emu.memType.snesDebug) end\n emu.setInput(buttons,0)')
 script=script.replace('frame%600==0 or (frame>=3000 and frame%100==0)', 'frame%600==0 or (frame>=14000 and frame%10==0)')
 script=script.replace('frame=frame+1', 'frame=frame+1\n if frame>=14450 then windowlog:write(string.format("%d %02X %02X %02X %02X\\n",frame,read(0x7ffef0),read(0x7e18b4),read(0x7e18b5),read(0x7e18ba)));windowlog:flush() end')
 script=script.replace('f:close();state:close()', 'f:close();state:close();windowlog:close()')
if len(sys.argv)>4 and sys.argv[4]=='fe_probe':
 script=script.replace('local seen={}',r"""local seen={}
local fe=assert(io.open(root..'fe_trace.tsv','w'))
fe:write('frame\tstage\tflags\taddress\n')
local function mark(stage)
 local function read(a) return emu.read(a,emu.memType.snesDebug) end
 local st=emu.getState();local ptr=read(0x50)|(read(0x51)<<8)|(read(0x52)<<16)
 fe:write(string.format('%d\t%s\t%02X\t%06X\n',frame,stage,read(0x18c0),(ptr+(st['cpu.y']&255))&0xffffff));fe:flush()
end
emu.addMemoryCallback(function() mark('before_FE') end,emu.callbackType.exec,0x84e3db)
emu.addMemoryCallback(function() mark('common_end') end,emu.callbackType.exec,0x84e3e0)
""")
 script=script.replace('frame%600==0 or (frame>=3000 and frame%100==0)','frame%600==0 or (frame>=2500 and frame%10==0)')
if len(sys.argv)>4 and sys.argv[4]=='choice_cursor':
 script=script.replace('emu.setInput(buttons,0)', 'if frame>=3140 and frame<3144 then buttons.down=true end\n emu.setInput(buttons,0)')
if len(sys.argv)>4 and sys.argv[4] in ('alias_renamed','alias_wide'):
 script=script.replace('emu.setInput(buttons,0)', 'if frame==2900 then local name={18,29,26,20,22,255}; for i,v in ipairs(name) do emu.write(0x7e1b5f+i-1,v,emu.memType.snesDebug) end end\n emu.setInput(buttons,0)')
 if sys.argv[4]=='alias_wide':script=script.replace('{18,29,26,20,22,255}','{40,40,40,40,40,255}')
if len(sys.argv)>4 and sys.argv[4]=='party_names':
 script=script.replace('emu.setInput(buttons,0)', 'if frame==2900 then local a={18,29,26,20,22,255}; local b={19,32,35,26,36,255}; for i,v in ipairs(a) do emu.write(0x7e1b71+i-1,v,emu.memType.snesDebug) end; for i,v in ipairs(b) do emu.write(0x7e1b7a+i-1,v,emu.memType.snesDebug) end end\n emu.setInput(buttons,0)')
if len(sys.argv)>4 and sys.argv[4] in ('auto','status_probe','place_probe'):
 script=script.replace('frame>2500 and frame<3000','frame>2500')
if len(sys.argv)>4 and sys.argv[4] in ('config','menu','skills_scan','skills_traps','skills_magic1','skills_magic2','skills_magic3','items','inventory','inventory_fruits','inventory_widths','inventory_scan','inventory_action','inventory_equip','inventory_give','inventory_use','confirm_menu','confirm_b','combat_window','walk_probe','corridor_probe'):
 gate=int(sys.argv[5]) if len(sys.argv)>5 else 14500
 script=script.replace('frame>2500 and frame<3000','frame>2500')
 script=script.replace('local seen={}','local seen={}\nlocal menu_sent_at=nil')
 script=script.replace('emu.setInput(buttons,0)',f'''if frame>={gate} then
  local active=(read(0x18c0)&1)~=0
  if not active and not menu_sent_at then menu_sent_at=frame end
  buttons.a=active and frame%30<4
  buttons.x=menu_sent_at~=nil and frame-menu_sent_at<4
  buttons.start=false
  ITEMINPUT
 end
 emu.setInput(buttons,0)''')
 item_input=''
 if sys.argv[4] in ('config','items','skills_scan','skills_traps','skills_magic1','skills_magic2','skills_magic3','inventory','inventory_fruits','inventory_widths','inventory_scan','inventory_action','inventory_equip','inventory_give','inventory_use'):
  item_input='if menu_sent_at then buttons.a=frame>=menu_sent_at+120 and frame<menu_sent_at+124 end'
 if sys.argv[4]=='config':
  item_input+='\nif menu_sent_at then local t=frame-menu_sent_at; buttons.down=(t>=60 and t<64) or (t>=90 and t<94) end'
 if sys.argv[4] in ('skills_scan','skills_traps','skills_magic1','skills_magic2','skills_magic3'):
  limit=1084 if sys.argv[4].startswith('skills_magic') else 604
  item_input+='\nif menu_sent_at then local t=frame-menu_sent_at; buttons.down=(t>=60 and t<64) or (t>=240 and t<'+str(limit)+' and (t-240)%120<4) end'
  if sys.argv[4]=='skills_traps':item_input+='\nif menu_sent_at then local t=frame-menu_sent_at; buttons.right=t>=40 and t<44 end'
 if sys.argv[4] in ('inventory_scan','inventory_fruits','inventory_widths'):
  limit=484 if sys.argv[4]=='inventory_widths' else 1084
  item_input+='\nif menu_sent_at then local t=frame-menu_sent_at; buttons.down=t>=240 and t<'+str(limit)+' and (t-240)%120<4 end'
 if sys.argv[4] in ('inventory_action','inventory_equip','inventory_give','inventory_use'):
  item_input+='\nif menu_sent_at then local t=frame-menu_sent_at; buttons.a=buttons.a or (t>=240 and t<244) end'
 if sys.argv[4] in ('inventory_equip','inventory_give'):
  item_input+='\nif menu_sent_at then local t=frame-menu_sent_at; buttons.right=t>=360 and t<364; buttons.a=buttons.a or (t>=480 and t<484) end'
 if sys.argv[4]=='inventory_use':
  item_input+='\nif menu_sent_at then local t=frame-menu_sent_at; buttons.a=buttons.a or (t>=480 and t<484) end'
 script=script.replace('ITEMINPUT',item_input)
 script=script.replace('frame>=3000',f'frame>={max(gate-1000,3000)}')
 script=script.replace('emu.addMemoryCallback(trace,emu.callbackType.exec,0x84e3b8)', '''emu.addMemoryCallback(trace,emu.callbackType.exec,0x84e3b8)
local saved=false
local loaded=false
local inventory_seeded=false
emu.addMemoryCallback(function()
 LOADSTATE
 SEEDINVENTORY
 if frame>=GATE and not saved and (read(0x18c0)&1)==0 then
  saved=true
  local p=assert(io.open(root.."world.state","wb"));p:write(emu.createSavestate());p:close()
  local q=assert(io.open(root.."world_state_frame.txt","w"));q:write(tostring(frame));q:close()
 end
end,emu.callbackType.exec,0x00ff77)'''.replace('GATE',str(gate)))
 if len(sys.argv)>6:
  statepath=Path(sys.argv[6]).resolve().as_posix()
  start=int(sys.argv[7]) if len(sys.argv)>7 else 14500
  script=script.replace('LOADSTATE',f'''if not loaded then
  loaded=true
  local q=assert(io.open({statepath!r},"rb"));local data=q:read("*a");q:close()
  emu.loadSavestate(data);frame={start};return
 end''')
 else:script=script.replace('LOADSTATE','')
 if sys.argv[4] in ('inventory','inventory_fruits','inventory_widths','inventory_scan','inventory_action','inventory_equip','inventory_give','inventory_use'):
  script=script.replace('SEEDINVENTORY', '''if not inventory_seeded then
  inventory_seeded=true
  -- Diagnostic WRAM fixture matching native 82:E4A7 layout, not a game patch.
  local items={0x02,0x52,0x53,0x61,0x65,0x70,0x72,0x78}
  emu.write(0x7e1c30,#items,emu.memType.snesDebug)
  for i,item in ipairs(items) do
   emu.write(0x7e1c36+i-1,item,emu.memType.snesDebug)
   emu.write(0x7e1cae+i-1,0,emu.memType.snesDebug)
  end
 end''')
 elif sys.argv[4] in ('skills_scan','skills_traps','skills_magic1','skills_magic2','skills_magic3'):
  actor=1 if sys.argv[4]=='skills_traps' else 0
  first=0x93 if actor else 0x8b
  count=5
  if sys.argv[4].startswith('skills_magic'):
   first=0x9b+(int(sys.argv[4][-1])-1)*8;count=8
  script=script.replace('SEEDINVENTORY',f'''if not inventory_seeded then
  inventory_seeded=true
  emu.write(0x7e1d26+{actor},{count},emu.memType.snesDebug)
  for i=0,{count-1} do emu.write(0x7e1d2a+{actor}*16+i,{first}+i,emu.memType.snesDebug) end
 end''')
 else:script=script.replace('SEEDINVENTORY','')
 if sys.argv[4] in ('confirm_menu','confirm_b','combat_window','walk_probe','corridor_probe'):
  start=int(sys.argv[7]) if len(sys.argv)>7 else 14500
  button='a' if sys.argv[4]=='confirm_menu' else 'b'
  script=script.replace('emu.setInput(buttons,0)',f'''for key,_ in pairs(buttons) do buttons[key]=false end
 buttons.{button}=frame>={start+100} and frame<{start+104}
 emu.setInput(buttons,0)''')
  script=script.replace(f'frame>={max(gate-1000,3000)}',f'frame>={start}')
if len(sys.argv)>4 and sys.argv[4] in ('inventory','inventory_fruits','inventory_widths','inventory_scan','inventory_action','inventory_equip','inventory_give','inventory_use'):
 script=script.replace('local state=assert', 'local inventory=assert(io.open(root.."inventory_trace.tsv","w"))\ninventory:write("frame\\tcount\\titems\\tflags\\tblue_count\\tblue_items\\n")\nlocal state=assert')
 script=script.replace('frame=frame+1', '''frame=frame+1
 if frame%100==0 then
  local items={};local flags={};local blue={}
  for i=0,19 do
   items[#items+1]=string.format("%02X",read(0x7e1c36+i))
   flags[#flags+1]=string.format("%02X",read(0x7e1cae+i))
   blue[#blue+1]=string.format("%02X",read(0x7e1c4a+i))
  end
  inventory:write(string.format("%d\\t%d\\t%s\\t%s\\t%d\\t%s\\n",frame,read(0x7e1c30),table.concat(items),table.concat(flags),read(0x7e1c31),table.concat(blue)));inventory:flush()
 end''')
 script=script.replace('f:close();state:close()', 'f:close();state:close();inventory:close()')
if len(sys.argv)>4 and sys.argv[4] in ('skills_scan','skills_traps','skills_magic1','skills_magic2','skills_magic3'):
 script=script.replace('local state=assert', 'local skills=assert(io.open(root.."skills_trace.tsv","w"))\nskills:write("frame\\tred_count\\tblue_count\\tred_skills\\tblue_skills\\n")\nlocal state=assert')
 script=script.replace('frame=frame+1', '''frame=frame+1
 if frame%100==0 then
  local red={{}};local blue={{}}
  for i=0,15 do red[#red+1]=string.format("%02X",read(0x7e1d2a+i));blue[#blue+1]=string.format("%02X",read(0x7e1d3a+i)) end
  skills:write(string.format("%d\\t%d\\t%d\\t%s\\t%s\\n",frame,read(0x7e1d26),read(0x7e1d27),table.concat(red),table.concat(blue)));skills:flush()
 end'''.replace('{{}}','{}'))
 script=script.replace('f:close();state:close()', 'f:close();state:close();skills:close()')
if len(sys.argv)>4 and sys.argv[4]=='inventory_fruits':
 script=script.replace('local items={0x02,0x52,0x53,0x61,0x65,0x70,0x72,0x78}', 'local items={0x5f,0x60,0x61,0x62,0x63,0x64,0x65,0x66,0x72}')
if len(sys.argv)>4 and sys.argv[4]=='inventory_widths':
 script=script.replace('local items={0x02,0x52,0x53,0x61,0x65,0x70,0x72,0x78}', 'local items={0x5b,0x77,0x83,0x87}')
if len(sys.argv)>4 and sys.argv[4]=='status_probe':
 script=script.replace('local seen={}',r"""local seen={}
local status=assert(io.open(root..'status_reads.tsv','w'))
status:write('frame\taddress\tpc\ta\tx\ty\n')
emu.addMemoryCallback(function(address,value)
 local st=emu.getState()
 status:write(string.format('%d\t%06X\t%06X\t%04X\t%04X\t%04X\n',frame,address,st['cpu.pc'],st['cpu.a'],st['cpu.x'],st['cpu.y']));status:flush()
end,emu.callbackType.read,0x85f565,0x85f5e8)
""")
 script=script.replace('f:close();state:close()', 'f:close();state:close();status:close()')
if len(sys.argv)>4 and sys.argv[4] in ('place_probe','corridor_probe','load_title'):
 script=script.replace('local seen={}',r"""local seen={}
local places=assert(io.open(root..'place_reads.tsv','w'))
places:write('frame\taddress\tpc\n');places:flush()
local function placeRead(address,value)
 local st=emu.getState();places:write(string.format('%d\t%06X\t%06X\n',frame,address,st['cpu.pc']));places:flush()
end
emu.addMemoryCallback(placeRead,emu.callbackType.read,0xc8f2a7,0xc8f3ff)
emu.addMemoryCallback(placeRead,emu.callbackType.read,0x48f2a7,0x48f3ff)
emu.addMemoryCallback(placeRead,emu.callbackType.read,0x2472a7,0x2473ff,emu.cpuType.snes,emu.memType.snesPrgRom)
emu.addMemoryCallback(placeRead,emu.callbackType.read,0x0a1bc3,0x0a1bd0,emu.cpuType.snes,emu.memType.snesPrgRom)
""")
 script=script.replace('f:close();state:close()', 'f:close();state:close();places:close()')
if len(sys.argv)>4 and sys.argv[4] in ('walk_probe','corridor_probe'):
 script=script.replace('buttons.x=menu_sent_at~=nil and frame-menu_sent_at<4','buttons.x=false')
 script=script.replace('emu.setInput(buttons,0)', 'buttons.right=frame>=22200 and frame<22240 and (read(0x18c0)&1)==0; buttons.down=((frame>=22240 and frame<22340) or (frame>=22450 and frame<22550)) and (read(0x18c0)&1)==0; buttons.left=frame>=22400 and frame<22450 and (read(0x18c0)&1)==0\n emu.setInput(buttons,0)')
 script=script.replace('local seen={}',r"""local seen={}
local route_saved=false
emu.addMemoryCallback(function()
 if frame>=23990 and not route_saved then
  route_saved=true
  local data=emu.createSavestate()
  local q=assert(io.open(root..'route.state','wb'));q:write(data);q:close()
  local p=assert(io.open(root..'route_frame.txt','w'));p:write(tostring(frame));p:close()
 end
end,emu.callbackType.exec,0x00ff77)
""")
if len(sys.argv)>4 and sys.argv[4]=='corridor_probe':
 script=script.replace('emu.setInput(buttons,0)', 'buttons.up=((frame>=26100 and frame<26140) or (frame>=26190 and frame<26250)) and (read(0x18c0)&1)==0; buttons.right=frame>=26140 and frame<26190 and (read(0x18c0)&1)==0; buttons.a=buttons.a or (frame>=26260 and frame<26264)\n emu.setInput(buttons,0)')
if len(sys.argv)>4 and sys.argv[4] in ('walk_probe','corridor_probe'):
 script=script.replace('frame>=23990',f'frame>={frames-10}')
if len(sys.argv)>4 and sys.argv[4]=='corridor_probe':
 script=script.replace('emu.setInput(buttons,0)', 'if frame>=28100 then buttons.a=frame%90<4 end\n emu.setInput(buttons,0)')
if len(sys.argv)>8 and sys.argv[8] in ('confirmation_no','confirmation_yes'):
 if sys.argv[8]=='confirmation_no':
  script=script.replace('emu.setInput(buttons,0)', 'if frame>=28490 and frame<28494 then buttons.down=true end\n emu.setInput(buttons,0)')
 script=script.replace('emu.setInput(buttons,0)', 'if frame>=28534 then buttons.a=false end\n emu.setInput(buttons,0)')
 script=script.replace('frame=frame+1',r"""frame=frame+1
 if frame==28100 or frame==28700 then
  local f=assert(io.open(root..string.format('sram_%d.bin',frame),'wb'));local out={}
  for i=0,8191 do out[#out+1]=string.char(emu.read(i,emu.memType.snesSaveRam)) end
  f:write(table.concat(out));f:close()
 end
""")
if len(sys.argv)>8 and sys.argv[8]=='load_game':
 script=script.replace('buttons.a=frame>=1900 and frame<1904', 'buttons.a=(frame>=1900 and frame<1904) or (frame>=2500 and frame<2504)')
if len(sys.argv)>8 and sys.argv[8] in ('save_dump','caption_codec','name_codec','menu_codec'):
 if sys.argv[8]=='save_dump':
  script=script.replace('emu.setInput(buttons,0)', 'buttons.a=false;buttons.x=false;buttons.up=false;buttons.down=false;buttons.right=false;buttons.left=false\n emu.setInput(buttons,0)')
 script=script.replace('frame=frame+1',r"""frame=frame+1
 if frame==30010 then
  local f=assert(io.open(root..'memory_types.txt','w'))
  for k,v in pairs(emu.memType) do f:write(k..'='..tostring(v)..'\n') end;f:close()
  local st=emu.getState();local f=assert(io.open(root..'ppu_state.txt','w'))
  for k,v in pairs(st) do if string.find(string.lower(k),'ppu') then f:write(k..'='..tostring(v)..'\n') end end;f:close()
  for k,v in pairs(emu.memType) do
   if k=='snesVideoRam' or k=='snesWorkRam' or k=='snesSpriteRam' or k=='snesCgRam' then
    local f=assert(io.open(root..k..'.bin','wb'));local out={}
    for i=0,(k=='snesWorkRam' and 131071 or (k=='snesSpriteRam' and 543 or (k=='snesCgRam' and 511 or 65535))) do out[#out+1]=string.char(emu.read(i,v)) end;f:write(table.concat(out));f:close()
   end
  end
 end
""")
if len(sys.argv)>8 and sys.argv[8]=='save_trace':
 script=script.replace('local seen={}',r"""local seen={}
local maplog=assert(io.open(root..'save_map_writes.tsv','w'))
maplog:write('frame address value pc dp2f dp3b dp50\n');maplog:flush()
local function ptr(a) return read(a)|(read(a+1)<<8)|(read(a+2)<<16) end
emu.addMemoryCallback(function(address,value)
 local st=emu.getState();maplog:write(string.format('%d %06X %02X %06X %06X %06X %06X\n',frame,address,value,st['cpu.pc'],ptr(0x2f),ptr(0x3b),ptr(0x50)));maplog:flush()
end,emu.callbackType.write,0x19c52,0x19c6b,emu.cpuType.snes,emu.memType.snesWorkRam)
local wp=0
local function wramPort(address,value)
 local reg=address&65535
 if reg==0x2181 then wp=(wp&0x1ff00)|value
 elseif reg==0x2182 then wp=(wp&0x100ff)|(value<<8)
 elseif reg==0x2183 then wp=(wp&65535)|((value&1)<<16)
 elseif reg==0x2180 then
  if wp>=0x19c52 and wp<=0x19c6b then
   local st=emu.getState();maplog:write(string.format('PORT %d %05X %02X %06X %06X %06X\n',frame,wp,value,st['cpu.pc'],ptr(0x2f),ptr(0x3b)));maplog:flush()
  end
  wp=(wp+1)&0x1ffff
 end
end
emu.addMemoryCallback(wramPort,emu.callbackType.write,0x002180,0x002183)
emu.addMemoryCallback(wramPort,emu.callbackType.write,0x802180,0x802183)

""")
 script=script.replace('f:close();state:close()', 'f:close();state:close();maplog:close()')
if len(sys.argv)>8 and sys.argv[8] in ('save_dump','caption_codec','name_codec','menu_codec'):
 script=script.replace('frame==30010',f'frame=={frames-10}')
if len(sys.argv)>8 and sys.argv[8]=='save_trace':
 script=script.replace('local seen={}', 'local seen={}\nlocal header_found=false')
 script=script.replace('frame=frame+1',r"""frame=frame+1
 if not header_found then
  local expected={0xb3,0x22,0xf2,0x22,0xf9,0x22,0xf9,0x22,0xfd,0x22,0xdf,0x22}
  local ok=true
  for i,v in ipairs(expected) do if emu.read(0x19c52+i-1,emu.memType.snesWorkRam)~=v then ok=false;break end end
  if ok then header_found=true;local f=assert(io.open(root..'header_appears.txt','w'));f:write(tostring(frame));f:close() end
 end
""")
if len(sys.argv)>8 and sys.argv[8]=='save_trace':
 script=script.replace('local seen={}',r"""local seen={}
local micro_started=false
local previous_word=-1
local previous_pc=0
local micro=assert(io.open(root..'save_microtrace.tsv','w'))
local micro_calls=0
local function microStep()
 micro_calls=micro_calls+1
 if micro_calls==1 then micro:write('ALIVE frame='..tostring(frame)..'\n');micro:flush() end
 if frame<28390 or frame>28402 then return end
 local st=emu.getState()
 local w=emu.read(0x19c52,emu.memType.snesWorkRam)|(emu.read(0x19c53,emu.memType.snesWorkRam)<<8)
 if w~=previous_word then
  micro:write(string.format('%d %04X prevPC=%06X PC=%06X X=%04X Y=%04X DP2F=%06X DP3B=%06X DP3E=%06X\n',frame,w,previous_pc,st['cpu.pc'],st['cpu.x'],st['cpu.y'],read(0x2f)|(read(0x30)<<8)|(read(0x31)<<16),read(0x3b)|(read(0x3c)<<8)|(read(0x3d)<<16),read(0x3e)|(read(0x3f)<<8)|(read(0x40)<<16)));micro:flush();previous_word=w
 end
 previous_pc=st['cpu.pc']
end
local micro_ref=emu.addMemoryCallback(microStep,emu.callbackType.exec,0,0xffffff)
micro:write('REGISTER ref='..tostring(micro_ref)..' type='..tostring(emu.callbackType.exec)..'\n');micro:flush()
""")
 script=script.replace('f:close();state:close()', 'f:close();state:close();micro:write("COUNT="..tostring(micro_calls).."\\n");micro:close()')
if len(sys.argv)>8 and sys.argv[8] in ('save_codec','caption_codec','name_codec','menu_codec'):
 script=script.replace('local seen={}',r"""local seen={}
local codec=assert(io.open(root..'codec_calls.tsv','w'))
local source=0;local dest=0
local function pointer(a) return read(a)|(read(a+1)<<8)|(read(a+2)<<16) end
local function codecStart()
 source=pointer(0x3e);dest=pointer(0x47)
 codec:write(string.format('START %d %06X %06X\n',frame,source,dest));codec:flush()
end
local function codecEnd()
 local last=pointer(0x47);local n=last-dest
 codec:write(string.format('END %d %06X %06X %d\n',frame,source,last,n));codec:flush()
 if frame>=28000 and n>0 and n<=32768 then
  local f=assert(io.open(root..string.format('decoded_%06X_%06X.bin',source,dest),'wb'));local out={}
  for i=0,n-1 do out[#out+1]=string.char(read(dest+i)) end;f:write(table.concat(out));f:close()
 end
end
emu.addMemoryCallback(codecStart,emu.callbackType.exec,0x80ae30)
emu.addMemoryCallback(codecEnd,emu.callbackType.exec,0x80ae41)
""")
 script=script.replace('f:close();state:close()', 'f:close();state:close();codec:close()')
if len(sys.argv)>8 and sys.argv[8] in ('caption_codec','name_codec','menu_codec'):
 script=script.replace('frame>=28000 and n>0','frame>=0 and n>0')
 if sys.argv[8]!='menu_codec':
  script=script.replace('emu.setInput(buttons,0)', ('if frame>=2000 then buttons.start=false;buttons.a=false end\n emu.setInput(buttons,0)' if sys.argv[8]=='name_codec' else 'if frame>=1800 then buttons.start=false;buttons.a=false end\n emu.setInput(buttons,0)'))
if len(sys.argv)>8 and sys.argv[8]=='title_oam_trace':
 script=script.replace('emu.setInput(buttons,0)', 'if frame>=1800 then buttons.start=false;buttons.a=false end\n emu.setInput(buttons,0)')
 script=script.replace('local seen={}',r"""local seen={}
local ol=assert(io.open(root..'oam_writes.tsv','w'));local count=0
emu.addMemoryCallback(function(address,value)
 if frame<1700 or frame>2200 or count>=120 then return end
 count=count+1;local st=emu.getState()
 if count==1 then for k,v in pairs(st) do if string.find(k,'cpu') then ol:write(k..'='..tostring(v)..'\n') end end end
 ol:write(string.format('%d %06X %02X PC%06X A%04X X%04X Y%04X D%04X\n',frame,address,value,st['cpu.pc'],st['cpu.a'],st['cpu.x'],st['cpu.y'],st['cpu.d']))
 if count==1 then for i=0,127 do ol:write(string.format('%02X',read(i))) end;ol:write('\n') end
 ol:flush()
end,emu.callbackType.write,0x218,0x227,emu.cpuType.snes,emu.memType.snesWorkRam)
""")
 script=script.replace('f:close();state:close()', 'f:close();state:close();ol:close()')
if any(option in sys.argv for option in ('world_up','world_down','world_left','world_right','world_up_left','world_up_right','world_down_left','world_down_right','world_idle')):
 direction=next(option.removeprefix('world_') for option in sys.argv if option in ('world_up','world_down','world_left','world_right','world_up_left','world_up_right','world_down_left','world_down_right','world_idle'))
 pressed=';'.join(f'buttons.{key}=not active' for key in direction.split('_') if key!='idle')
 script=script.replace('then capture(frame);f:flush() end',f'or frame=={frames-20} then capture(frame);f:flush() end')
 script=script.replace('if frame%600==0 or (frame>=3000 and frame%100==0) then',f'if frame=={frames-20} or frame%600==0 or (frame>=3000 and frame%100==0) then')
 script=script.replace('emu.setInput(buttons,0)',f"for key,_ in pairs(buttons) do buttons[key]=false end;local active=(read(0x7e18c0)&1)~=0;buttons.a=active and frame%30<4;{pressed};emu.setInput(buttons,0)")
 script=script.replace('local seen={}',r"""local seen={}
local ending_saved=false
emu.addMemoryCallback(function()
 if frame>=ENDSAVE and not ending_saved then
  ending_saved=true;local f=assert(io.open(root..'route.state','wb'));f:write(emu.createSavestate());f:close()
  local g=assert(io.open(root..'route_frame.txt','w'));g:write(tostring(frame));g:close()
 end
end,emu.callbackType.exec,0x00ff77)
""".replace('ENDSAVE',str(frames-20)))
for option in sys.argv[9:]:
 if option.startswith('inventory_first_'):
  item=int(option.removeprefix('inventory_first_'),16)
  if not 1<=item<=138:raise ValueError('Inventory diagnostic item id out of range')
  script=script.replace('local items={0x02,',f'local items={{0x{item:02x},')
if 'menu_phase_trace' in sys.argv:
 script=script.replace('local seen={}',"local seen={}\nlocal phase=assert(io.open(root..'menu_phase.tsv','w'));local lastphase=''")
 script=script.replace('frame=frame+1',r"""frame=frame+1
 if frame>=24000 then
  local p=read(0x7e1883)|(read(0x7e1884)<<8)
  local key=string.format('%04X %02X %02X %02X %02X %02X',p,read(0x7e1880),read(0x7e189c),read(0x7e18a5),read(0x7e18ba),read(0x7e18c0))
  if key~=lastphase then phase:write(tostring(frame)..' '..key..'\n');phase:flush();lastphase=key end
 end
""")
if 'mainmenu_selection_trace' in sys.argv:
 script=script.replace('local seen={}',r"""local seen={}
local mt=assert(io.open(root..'mainmenu_selection.tsv','w'))
emu.addMemoryCallback(function()
 mt:write(string.format('%d %02X %02X\n',frame,read(0x7e1800),read(0x7e189c)));mt:flush()
end,emu.callbackType.exec,0x828d68)
""")
if 'font_enqueue_trace' in sys.argv:
 report=json.loads(Path(sys.argv[2]).with_suffix('.build.json').read_text());h=report['inventory_command_details']['hooks'][0];rawrom=Path(sys.argv[2]).read_bytes();pc=(h['body_cpu']>>16&127)*32768+(h['body_cpu']&32767);body=rawrom[pc:pc+h['bytes']];post=h['body_cpu']+body.index(bytes.fromhex('22c9b580'))+4
 code=r"""local seen={}
local en=assert(io.open(root..'font_enqueue.tsv','w'))
local function dump(stage)
 if frame<53400 or frame>53430 then return end
 local st=emu.getState();local p=read(0x3b)|(read(0x3c)<<8)|(read(0x3d)<<16)
 en:write(string.format('%d %s D%04X P%02X PTR%06X Q%02X ',frame,stage,st['cpu.d'],st['cpu.ps'],p,read(0x6b)))
 for i=0,10 do en:write(string.format('%02X',read(p+i))) end;en:write('\n')
 for i=0,read(0x6b)-2,2 do en:write(string.format('Q%02X D%04X S%04X B%02X L%04X\n',i,read(0x460+i)|(read(0x461+i)<<8),read(0x4e0+i)|(read(0x4e1+i)<<8),read(0x520+i),read(0x560+i)|(read(0x561+i)<<8))) end;en:flush()
end
emu.addMemoryCallback(function() dump('B5C9') end,emu.callbackType.exec,0x80b5c9)
"""
 code+=f"emu.addMemoryCallback(function() dump('AFTER') end,emu.callbackType.exec,{post})\n"
 script=script.replace('local seen={}',code)
if 'font_dma_register_trace' in sys.argv:
 script=script.replace('local seen={}',r"""local seen={}
local dq=assert(io.open(root..'font_dma_registers.tsv','w'))
local function transfer(address,value)
 if frame<53400 or frame>53430 then return end
 local st=emu.getState()
 for ch=0,7 do
  if value&(1<<ch)~=0 then
   local p=0x4300+ch*16;local src=read(p+2)|(read(p+3)<<8)|(read(p+4)<<16);local size=read(p+5)|(read(p+6)<<8)
   dq:write(string.format('%d PC%02X%04X CH%d SRC%06X SIZE%04X\n',frame,st['cpu.k'],st['cpu.pc'],ch,src,size));dq:flush()
  end
 end
end
for _,base in ipairs({0x000000,0x800000,0x820000}) do emu.addMemoryCallback(transfer,emu.callbackType.write,base+0x420b,base+0x420b) end
""")
if 'font_queue_trace' in sys.argv:
 script=script.replace('local seen={}',r"""local seen={}
local qt=assert(io.open(root..'font_queue.tsv','w'))
emu.addMemoryCallback(function()
 if frame<53400 or frame>53430 then return end
 local n=read(0x6b)
 for i=0,n-2,2 do
  local dest=read(0x460+i)|(read(0x461+i)<<8);local size=read(0x560+i)|(read(0x561+i)<<8)
  local src=read(0x4e0+i)|(read(0x4e1+i)<<8)|(read(0x520+i)<<16)
  local mode=read(0x4a0+i)|(read(0x4a1+i)<<8)
  qt:write(string.format('%d %02X DEST%04X SIZE%04X SRC%06X MODE%04X\n',frame,i,dest,size,src,mode));qt:flush()
 end
end,emu.callbackType.exec,0x80b65a)
""")
if 'battle_announcement_trace' in sys.argv:
 script=script.replace('frame%100==0','frame%10==0')
 if 'announcement_approach' in sys.argv:
  script=script.replace('emu.setInput(buttons,0)', 'buttons.up=frame>=51930 and frame<52340 and (read(0x7e18c0)&1)==0;emu.setInput(buttons,0)')
 script=script.replace('local seen={}',r'''local seen={}
local af=assert(io.open(root..'battle_announcements.jsonl','w'))
emu.addMemoryCallback(function()
 if frame<51900 or frame>53150 then return end
 local ptr=read(0x18c1)|(read(0x18c2)<<8)|(read(0x18c3)<<16);local st=emu.getState();local data=''
 for i=0x18c0,0x18df do data=data..string.format('%02X',read(i)) end
 af:write(string.format('{"frame":%d,"stage":"entry","pointer":%d,"level":%d,"state_hex":"%s","sp":%d}\n',frame,ptr,read(0x1f3),data,st['cpu.sp']));af:flush()
end,emu.callbackType.exec,0x84e30d)
local function source_read(address,value)
 if frame<51900 or frame>53150 then return end
 local st=emu.getState();af:write(string.format('{"frame":%d,"stage":"read","address":%d,"pc":%d,"value":%d}\n',frame,address,(st['cpu.k']<<16)|st['cpu.pc'],value));af:flush()
end
emu.addMemoryCallback(source_read,emu.callbackType.read,0x84f7c0,0x84f7cf)
emu.addMemoryCallback(source_read,emu.callbackType.read,0x84f894,0x84f8a7)
''')
if 'announcement_center_register_trace' in sys.argv:
 details=json.loads(Path(sys.argv[2]).with_suffix('.build.json').read_text())['battle_announcement_details'] if 'compiled_announcement_trace' in sys.argv else json.loads(Path('work/battle_announcements_center28.json').read_text())
 body=details.get('helper_cpu',((0x80+details['helper_pc']//32768)<<16)|0x8000|(details['helper_pc']%32768))
 code=r'''local seen={}
local cr=assert(io.open(root..'announcement_center_registers.jsonl','w'));local before=nil
local function snap()
 local st=emu.getState();local dp='';for i=0,127 do dp=dp..string.format('%02X',read(i)) end
 return {a=st['cpu.a'],x=st['cpu.x'],y=st['cpu.y'],p=st['cpu.ps'],dbr=st['cpu.dbr'],sp=st['cpu.sp'],dp=dp}
end
'''
 code+=f"emu.addMemoryCallback(function() before=snap() end,emu.callbackType.exec,{body+4})\n"
 code+=f'''emu.addMemoryCallback(function()
 if not before then return end;local after=snap();local ok=true;for key,value in pairs(before) do ok=ok and value==after[key] end
 local ptr=read(0x18c1)|(read(0x18c2)<<8)|(read(0x18c3)<<16)
 cr:write(string.format('{{"frame":%d,"pointer":%d,"preserved":%s,"column":%d}}\\n',frame,ptr,tostring(ok),read(0x18c9)));cr:flush();before=nil
end,emu.callbackType.exec,{body+details['helper_bytes']-1})\n'''
 script=script.replace('local seen={}',code)
for opt in sys.argv:
 if opt.startswith('announcement_level_'):
  value=int(opt.removeprefix('announcement_level_'));assert 0<=value<=255
  grid_pointer=next((x['body_cpu'] for x in json.loads(Path(sys.argv[2]).with_suffix('.build.json').read_text())['battle_announcement_details']['texts'] if x['id']=='N000.message'),0x84f7c0) if 'compiled_announcement_trace' in sys.argv else 0x84f900
  script=script.replace('local ptr=read(0x18c1)|(read(0x18c2)<<8)|(read(0x18c3)<<16);local st',f'local ptr=read(0x18c1)|(read(0x18c2)<<8)|(read(0x18c3)<<16);if ptr=={grid_pointer} then emu.write(0x7e01f3,{value},emu.memType.snesDebug) end;local st')
if 'inventory_queue_trace' in sys.argv:
 details=json.loads(Path(sys.argv[2]).with_suffix('.build.json').read_text())['inventory_command_details'];gate=int(sys.argv[5])
 code=r'''local seen={}
local qlog=assert(io.open(root..'inventory_queue.jsonl','w'));local seeded={}
local function word(a) return read(a)|(read(a+1)<<8) end
local function queue(stage,hook)
 if frame<GATE then return end
 local jobs={};for i=0,math.min(read(0x6b),64)-2,2 do
 jobs[#jobs+1]=string.format('{"slot":%d,"dest":%d,"size":%d,"mode":%d,"source":%d,"bank_word":%d}',i,word(0x460+i),word(0x560+i),word(0x4a0+i),word(0x4e0+i)|((read(0x520+i))<<16),word(0x520+i))
 end
 qlog:write(string.format('{"frame":%d,"stage":"%s","hook":%d,"generation":%d,"count":%d,"jobs":[%s]}\n',frame,stage,hook,read(0x0e),read(0x6b),table.concat(jobs,',')));qlog:flush()
end
local function seed(kind)
 if seeded[kind] or frame<GATE then return end
 if kind>0 then
  local active=read(0x187f)==0x0a or read(0x187f)==0x0c
  for i=0,math.min(read(0x1888),16)-1 do local m=read(0x1889+i);active=active or m==0x0a or m==0x0c end
  if not active then return end
 end
 seeded[kind]=true
 local old=(kind==0) and BASE_SOURCE or VARIANT_SOURCE
 if read(0x1800)&1~=0 then old=old-4096 end
 local n=read(0x6b);assert(n<=62,'No room for diagnostic font queue fixture')
 local function put(a,v) emu.write(a,v&255,emu.memType.snesDebug);emu.write(a+1,(v>>8)&255,emu.memType.snesDebug) end
 put(0x460+n,0x7000);put(0x560+n,0x1000);put(0x4a0+n,0x1801);put(0x4e0+n,old&65535);put(0x520+n,0x8000|(old>>16));emu.write(0x6b,n+2,emu.memType.snesDebug)
 queue('seed',0)
end
local function dma(address,value)
 if frame<GATE then return end
 for ch=0,7 do if value&(1<<ch)~=0 then
 local p=0x4300+ch*16;local src=word(p+2)|(read(p+4)<<16);local size=word(p+5)
 if src>>16==0xff and size==0x1000 then
 qlog:write(string.format('{"frame":%d,"stage":"dma","source":%d,"size":%d}\n',frame,src,size));qlog:flush()
 end end end
end
for _,base in ipairs({0x000000,0x800000,0x820000}) do emu.addMemoryCallback(dma,emu.callbackType.write,base+0x420b,base+0x420b) end
'''.replace('GATE',str(gate)).replace('BASE_SOURCE',str(((0x80+details['data_addresses'][3]//32768)<<16)|0x8000|(details['data_addresses'][3]%32768))).replace('VARIANT_SOURCE',str(((0x80+details['data_addresses'][1]//32768)<<16)|0x8000|(details['data_addresses'][1]%32768)))
 for n,h in enumerate(details['hooks']):
  seed=f"seed({n});" if 'inventory_queue_seed' in sys.argv else ''
  code+=f"emu.addMemoryCallback(function() {seed}queue('enter',{h['hook_cpu']}) end,emu.callbackType.exec,{h['hook_cpu']})\n"
  code+=f"emu.addMemoryCallback(function() queue('leave',{h['hook_cpu']}) end,emu.callbackType.exec,{h['restored_cpu']})\n"
 script=script.replace('local seen={}',code)
if 'inventory_exit_dp_trace' in sys.argv:
 hooks=json.loads(Path(sys.argv[2]).with_suffix('.build.json').read_text())['inventory_command_details']['hooks'] if 'compiled_inventory_trace' in sys.argv else json.loads(Path('work/inventory_romdma_hooks27.json' if 'romdma_trace' in sys.argv else 'work/inventory_exit_hooks27.json').read_text())
 code=r"""local seen={}
local ef=assert(io.open(root..'inventory_exit_dp.jsonl','w'));local pending={}
local function snapshot()
 local st=emu.getState();local data='';for i=0x3b,0x4c do data=data..string.format('%02X',read(i)) end
 return {sp=st['cpu.sp'],x=st['cpu.x'],y=st['cpu.y'],dbr=st['cpu.dbr'],a=st['cpu.a'],ps=st['cpu.ps'],dp=data}
end
local function leave(kind)
 local before=pending[kind];if not before then return end;pending[kind]=nil;local after=snapshot()
 local ok=before.sp==after.sp and before.x==after.x and before.y==after.y and before.dbr==after.dbr and before.a==after.a and before.ps==after.ps and before.dp==after.dp
 ef:write(string.format('{"frame":%d,"hook":%d,"preserved":%s,"sp":%d}\n',frame,kind,tostring(ok),after.sp));ef:flush()
end
"""
 for h in hooks:
  code+=f"emu.addMemoryCallback(function() pending[{h['hook_cpu']}]=snapshot() end,emu.callbackType.exec,{h['hook_cpu']})\n"
  code+=f"emu.addMemoryCallback(function() leave({h['hook_cpu']}) end,emu.callbackType.exec,{h['restored_cpu']})\n"
 script=script.replace('local seen={}',code)
for option in sys.argv[9:]:
 if option.startswith('inventory_flow_'):
  flow=option.removeprefix('inventory_flow_');gate=int(sys.argv[5]);events={'x':[(0,2)],'a':[(120,124),(240,244)],'b':[],'down':[],'right':[]}
  if flow in ('cancel','cancel_all'):events['b']=[(360,364),(480,484)]+([(600,604)] if flow=='cancel_all' else [])
  elif flow=='give_cancel':events['right']=[(360,364)];events['a']+=[(480,484)];events['b']=[(600,604),(720,724),(840,844)]
  elif flow=='use':events['a']+=[(480,484),(600,604)];events['b']=[(840,844),(960,964),(1080,1084)]
  elif flow=='discard_cancel':events['down']=[(360,364)];events['right']=[(420,424)];events['a']+=[(480,484)];events['b']=[(600,604),(720,724),(840,844),(960,964)]
  else:raise ValueError('Unknown inventory flow')
  presses=';'.join('buttons.'+key+'='+(' or '.join(f'(t>={lo} and t<{hi})' for lo,hi in ranges) if ranges else 'false') for key,ranges in events.items())
  script=script.replace('emu.setInput(buttons,0)',f'if frame>={gate} then for key,_ in pairs(buttons) do buttons[key]=false end;local t=frame-{gate};{presses} end;emu.setInput(buttons,0)')
if 'inventory_dp_trace' in sys.argv:
 script=script.replace('local seen={}',r"""local seen={}
local tracefile=assert(io.open(root..'inventory_dp_trace.jsonl','w'));local entries={}
local function snapshot()
 local st=emu.getState();local data=''
 for i=0x3b,0x4c do data=data..string.format('%02X',read(i)) end
 return {sp=st['cpu.sp'],x=st['cpu.x'],y=st['cpu.y'],dbr=st['cpu.dbr'],a=st['cpu.a'],ps=st['cpu.ps'],dp=data}
end
local function enter(kind) entries[kind]=snapshot() end
local function leave(kind)
 local before=entries[kind];if not before then return end;entries[kind]=nil
 local after=snapshot();local regs=before.sp==after.sp and before.x==after.x and before.y==after.y and before.dbr==after.dbr
 local flags=(before.ps&0x7d)==(after.ps&0x7d)
 tracefile:write(string.format('{"frame":%d,"kind":"%s","same_dp":%s,"same_registers":%s,"same_control_flags":%s,"sp_before":%d,"sp_after":%d}\n',frame,kind,tostring(before.dp==after.dp),tostring(regs),tostring(flags),before.sp,after.sp));tracefile:flush()
end
emu.addMemoryCallback(function() enter('inventory') end,emu.callbackType.exec,0x82e9a4)
emu.addMemoryCallback(function() leave('inventory') end,emu.callbackType.exec,0x82e9a9)
emu.addMemoryCallback(function() enter('config') end,emu.callbackType.exec,0x82d5d8)
emu.addMemoryCallback(function() leave('config') end,emu.callbackType.exec,0x82d5dd)
""")
if 'inventory_to_config' in sys.argv or 'inventory_to_custom' in sys.argv:
 gate=int(sys.argv[5]);custom='inventory_to_custom' in sys.argv
 extra=" or (t>=840 and t<844) or (t>=900 and t<904)" if custom else ""
 right="t>=960 and t<964" if custom else "false"
 confirm=" or (t>=1020 and t<1024)" if custom else ""
 script=script.replace('emu.setInput(buttons,0)',f"if frame>={gate} then for key,_ in pairs(buttons) do buttons[key]=false end;local t=frame-{gate};buttons.x=t<2;buttons.a=(t>=120 and t<124) or (t>=240 and t<244) or (t>=720 and t<724){confirm};buttons.b=(t>=360 and t<364) or (t>=480 and t<484);buttons.down=(t>=600 and t<604) or (t>=660 and t<664){extra};buttons.right={right} end;emu.setInput(buttons,0)")
if 'inventory_both' in sys.argv:
 script=script.replace('emu.write(0x7e1cae+i-1,0,emu.memType.snesDebug)',"emu.write(0x7e1cae+i-1,0,emu.memType.snesDebug);emu.write(0x7e1c4a+i-1,item,emu.memType.snesDebug);emu.write(0x7e1cc2+i-1,0,emu.memType.snesDebug)")
 script=script.replace('emu.write(0x7e1c30,#items,emu.memType.snesDebug)',"emu.write(0x7e1c30,#items,emu.memType.snesDebug);emu.write(0x7e1c31,#items,emu.memType.snesDebug)")
if 'battle_items_hold' in sys.argv:
 gate=int(sys.argv[5])
 script=script.replace('emu.setInput(buttons,0)',f"if frame>={gate} then for key,_ in pairs(buttons) do buttons[key]=false end;buttons.x=frame<{gate+2};buttons.a=(frame>={gate+120} and frame<{gate+124}) or (frame>={gate+240} and frame<{gate+244}) end;emu.setInput(buttons,0)")
 script=script.replace('frame%100==0','frame%10==0')
if 'battle_menu_hold' in sys.argv:
 gate=int(sys.argv[5])
 script=script.replace('emu.setInput(buttons,0)',f"if frame>={gate} then buttons.a=false;buttons.b=false;buttons.x=frame>={gate} and frame<{gate+2} end;emu.setInput(buttons,0)")
 script=script.replace('frame%100==0','frame%10==0')
for opt in sys.argv:
 if opt.startswith('battle_select_'):
  choice=int(opt.removeprefix('battle_select_'));assert 0<=choice<=4;gate=int(sys.argv[5])
  downs=' or '.join(f'(frame>={gate+100+i*60} and frame<{gate+104+i*60})' for i in range(choice)) or 'false'
  confirm=gate+160+choice*60
  script=script.replace('emu.setInput(buttons,0)',f'if frame>={gate} then for key,_ in pairs(buttons) do buttons[key]=false end;buttons.x=frame<{gate+2};buttons.down={downs};buttons.a=frame>={confirm} and frame<{confirm+4} end;emu.setInput(buttons,0)')
if 'battle_font_trace' in sys.argv:
 script=script.replace('local seen={}',r"""local seen={}
local ft=assert(io.open(root..'battle_font_descriptors.tsv','w'))
emu.addMemoryCallback(function()
 if frame<52000 then return end
 local p=read(0x3b)|(read(0x3c)<<8)|(read(0x3d)<<16)
 ft:write(string.format('%d %06X ',frame,p));for i=0,10 do ft:write(string.format('%02X',read(p+i))) end;ft:write('\n');ft:flush()
 local size=read(p+3)|(read(p+4)<<8);local dest=read(p+5)|(read(p+6)<<8);local source=read(p+7)|(read(p+8)<<8)|(read(p+9)<<16)
 if dest>=0x6000 and dest<0x8000 and size>0 and size<=8192 then
  local f=assert(io.open(root..string.format('upload_%d_%06X_%04X.bin',frame,source,dest),'wb'));local out={}
  for i=0,size-1 do out[#out+1]=string.char(read(source+i)) end;f:write(table.concat(out));f:close()
 end
end,emu.callbackType.exec,0x80b5c9)
""")
if 'font_buffer_trace' in sys.argv:
 script=script.replace('source=pointer(0x3e);dest=pointer(0x47)',r"""source=pointer(0x3e);dest=pointer(0x47)
 if source==0xdbae1f and frame>24000 then
  local f=assert(io.open(root..'font_work_buffer.bin','wb'));local out={}
  for i=0,16383 do out[#out+1]=string.char(read(0x7e2000+i)) end;f:write(table.concat(out));f:close()
 end
""")
 script=script.replace('local seen={}',r"""local seen={}
local ft=assert(io.open(root..'font_descriptors.tsv','w'))
emu.addMemoryCallback(function()
 if frame<24000 or frame>24024 then return end
 local p=read(0x3b)|(read(0x3c)<<8)|(read(0x3d)<<16)
 ft:write(string.format('%d %06X ',frame,p));for i=0,10 do ft:write(string.format('%02X',read(p+i))) end;ft:write('\n');ft:flush()
end,emu.callbackType.exec,0x80b5c9)
""")
if 'font_upload_trace' in sys.argv:
 script=script.replace('local last=pointer(0x47);local n=last-dest',r"""local last=pointer(0x47);local n=last-dest
 if source==0xdf86e6 then
  local f=assert(io.open(root..'font_return.txt','w'));local st=emu.getState()
  for k,v in pairs(st) do if string.find(k,'cpu') then f:write(k..'='..tostring(v)..'\n') end end
  for i=0,63 do f:write(string.format('%02X',read((st['cpu.sp']+i)&65535))) end;f:write('\n')
  for i=0,127 do f:write(string.format('%02X',read(i))) end;f:write('\n');f:close()
 end
""")
 script=script.replace('local seen={}',r"""local seen={}
local dma=assert(io.open(root..'font_dma.tsv','w'))
local function dmaWrite(address,value)
 if frame<24012 or frame>24024 then return end
 local st=emu.getState();dma:write(string.format('%d %06X %02X PC%02X%04X\n',frame,address,value,st['cpu.k'],st['cpu.pc']));dma:flush()
end
emu.addMemoryCallback(dmaWrite,emu.callbackType.write,0x004300,0x00437f)
emu.addMemoryCallback(dmaWrite,emu.callbackType.write,0x00420b,0x00420b)
emu.addMemoryCallback(dmaWrite,emu.callbackType.write,0x002116,0x002117)
""")
if 'config_custom' in sys.argv:
 script=script.replace("if menu_sent_at then local t=frame-menu_sent_at; buttons.down=(t>=60 and t<64) or (t>=90 and t<94) end", "if menu_sent_at then local t=frame-menu_sent_at; buttons.down=(t>=60 and t<64) or (t>=90 and t<94) or (t>=240 and t<244) or (t>=300 and t<304); buttons.right=t>=360 and t<364; buttons.a=buttons.a or (t>=420 and t<424) end")
if 'custom_rebind' in sys.argv:
 script=script.replace("if menu_sent_at then local t=frame-menu_sent_at; buttons.down=(t>=60 and t<64) or (t>=90 and t<94) end", "if menu_sent_at then local t=frame-menu_sent_at; buttons.down=(t>=60 and t<64) or (t>=90 and t<94) or (t>=240 and t<244) or (t>=300 and t<304) or (t>=760 and t<764) or (t>=820 and t<824) or (t>=880 and t<884) or (t>=940 and t<944); buttons.right=t>=360 and t<364; buttons.b=t>=600 and t<604; buttons.a=buttons.a or (t>=420 and t<424) or (t>=1000 and t<1004) end")
 script=script.replace('frame=frame+1',r"""frame=frame+1
 if frame==24550 or frame==24650 or frame==25100 then
  local f=assert(io.open(root..string.format('bindings_%d.json',frame),'w'))
  f:write(string.format('{"cursor":%d,"options":%d,"bindings":[',read(0x7e18a6),read(0x7e1d6a)))
  for i=0,3 do if i>0 then f:write(',') end;f:write(tostring(read(0x70079a+i*2)|(read(0x70079b+i*2)<<8))) end
  f:write(']}');f:close()
 end
""")
if 'config_toggle' in sys.argv:
 script=script.replace("if menu_sent_at then local t=frame-menu_sent_at; buttons.down=(t>=60 and t<64) or (t>=90 and t<94) end", "if menu_sent_at then local t=frame-menu_sent_at; buttons.down=(t>=60 and t<64) or (t>=90 and t<94) or (t>=300 and t<304) or (t>=420 and t<424) or (t>=540 and t<544); buttons.right=(t>=240 and t<244) or (t>=360 and t<364) or (t>=480 and t<484) or (t>=600 and t<604) end")
if 'config_trace' in sys.argv:
 script=script.replace('local seen={}',r"""local seen={}
local configlog=assert(io.open(root..'config_writes.tsv','w'))
local config_once=false
emu.addMemoryCallback(function(address,value)
 if frame<24000 then return end
 local st=emu.getState()
 if not config_once and value==0xc0 then config_once=true;local q=read(0x56)|(read(0x57)<<8)|(read(0x58)<<16);configlog:write(string.format('SOURCE56=%06X\n',q));for n=0,127 do configlog:write(string.format('%02X',read(q+n))) end;configlog:write('\n');for k,v in pairs(st) do if string.find(k,'cpu') then configlog:write(k..'='..tostring(v)..'\n') end end end
 configlog:write(string.format('%d %06X %02X PC%06X A%04X X%04X Y%04X D%04X\n',frame,address,value,st['cpu.pc'],st['cpu.a'],st['cpu.x'],st['cpu.y'],st['cpu.d']));configlog:flush()
end,emu.callbackType.write,0xd940,0xdb40,emu.cpuType.snes,emu.memType.snesWorkRam)
""")
if len(sys.argv)>9 and sys.argv[9] in ('title_up','title_down'):
 direction='up' if sys.argv[9]=='title_up' else 'down'
 script=script.replace('emu.setInput(buttons,0)', f'if frame>=1850 and frame<1854 then buttons.{direction}=true end\n emu.setInput(buttons,0)')
if len(sys.argv)>9 and sys.argv[9]=='name_down':
 script=script.replace('emu.setInput(buttons,0)', 'buttons.down=frame>=2200 and frame<2500 and frame%50<4\n emu.setInput(buttons,0)')
if len(sys.argv)>8 and sys.argv[8]=='name_codec':
 script=script.replace('if frame%600==0 or ',f'if frame=={frames-20} or frame%600==0 or ')
lua=out/'run.lua';lua.write_text(script)
marker=out/'complete.txt'
if marker.exists():marker.unlink()
manifest={'rom_sha256':hashlib.sha256(rom.read_bytes()).hexdigest(),
          'script_sha256':hashlib.sha256(lua.read_bytes()).hexdigest(),
          'mesen_sha256':hashlib.sha256((root/'work/mesen/Mesen.exe').read_bytes()).hexdigest(),
          'expected_frames':frames,'mode':sys.argv[4] if len(sys.argv)>4 else 'first_dialog'}
timeout_seconds=max(50,frames//150+10)
manifest['timeout_seconds']=timeout_seconds
if len(sys.argv)>6 and sys.argv[4] in ('config','menu','skills_scan','skills_traps','skills_magic1','skills_magic2','skills_magic3','items','inventory','inventory_fruits','inventory_widths','inventory_scan','inventory_action','inventory_equip','inventory_give','inventory_use','confirm_menu','confirm_b','combat_window','walk_probe','corridor_probe'):
 manifest['load_state_sha256']=hashlib.sha256(Path(sys.argv[6]).read_bytes()).hexdigest()
 manifest['load_state_frame']=int(sys.argv[7]) if len(sys.argv)>7 else 14500
 manifest['simulated_frames']=frames-manifest['load_state_frame']
 timeout_seconds=max(50,manifest['simulated_frames']//150+10)
 manifest['timeout_seconds']=timeout_seconds
if len(sys.argv)>4 and sys.argv[4] in ('inventory','inventory_fruits','inventory_widths','inventory_scan','inventory_action','inventory_equip','inventory_give','inventory_use'):
 manifest['diagnostic_fixture']={'character':0,'inventory_count_address':'7E1C30','item_ids':[0x02,0x52,0x53,0x61,0x65,0x70,0x72,0x78],'item_statuses':0,'purpose':'WRAM-only populated inventory renderer test, not natural item acquisition'}
if len(sys.argv)>4 and sys.argv[4] in ('skills_scan','skills_traps','skills_magic1','skills_magic2','skills_magic3'):
 actor=1 if sys.argv[4]=='skills_traps' else 0
 first=0x93 if actor else 0x8b
 count=5
 if sys.argv[4].startswith('skills_magic'):
  first=0x9b+(int(sys.argv[4][-1])-1)*8;count=8
 manifest['diagnostic_fixture']={'character':actor,'skill_ids':list(range(first,first+count)),'purpose':'WRAM-only skill text fixture, not natural learning or combat validation','magic_on_red_for_layout_only':sys.argv[4].startswith('skills_magic')}
if len(sys.argv)>4 and sys.argv[4]=='inventory_fruits':manifest['diagnostic_fixture']['item_ids']=list(range(0x5f,0x67))+[0x72]
if len(sys.argv)>4 and sys.argv[4]=='inventory_widths':
 manifest['diagnostic_fixture']['item_ids']=[0x5b,0x77,0x83,0x87]
 manifest['diagnostic_fixture']['mixed_key_items_on_red_for_layout_only']=True
(out/'run_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
with (out/'stdout.txt').open('wb') as stdout, (out/'stderr.txt').open('wb') as stderr:
 result=subprocess.run([str((root/'work/mesen/Mesen.exe').resolve()),'--testRunner',f'--timeout={timeout_seconds}','--doNotSaveSettings',str(lua),str(rom)],stdout=stdout,stderr=stderr,timeout=timeout_seconds+10)
print('exit',result.returncode,'completed',(out/'complete.txt').read_text() if (out/'complete.txt').exists() else 'NO')
manifest.update(exit_code=result.returncode,completed_frames=marker.read_text() if marker.exists() else None)
(out/'run_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
if result.returncode!=0 or manifest['completed_frames']!=str(frames):raise SystemExit('Emulation did not reach its declared end condition')
from PIL import Image
for path in out.glob('*.ppm'):Image.open(path).save(path.with_suffix('.png'))



