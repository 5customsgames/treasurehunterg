
local root='C:/Users/UniKennY/Documents/ChatGPT/Translation/work/emulation/alpha27_queue_battle_seeded/'
local f=assert(io.open(root.."trace.tsv","w"))
local inventory=assert(io.open(root.."inventory_trace.tsv","w"))
inventory:write("frame\tcount\titems\tflags\tblue_count\tblue_items\n")
local state=assert(io.open(root.."inputs.txt","w"))
local frame=0
local function read(a) return emu.read(a,emu.memType.snesDebug) end
local seen={}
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
emu.addMemoryCallback(function() pending[8579492]=snapshot() end,emu.callbackType.exec,8579492)
emu.addMemoryCallback(function() leave(8579492) end,emu.callbackType.exec,16761614)
emu.addMemoryCallback(function() pending[8552598]=snapshot() end,emu.callbackType.exec,8552598)
emu.addMemoryCallback(function() leave(8552598) end,emu.callbackType.exec,16761915)
emu.addMemoryCallback(function() pending[8553034]=snapshot() end,emu.callbackType.exec,8553034)
emu.addMemoryCallback(function() leave(8553034) end,emu.callbackType.exec,16762217)

local qlog=assert(io.open(root..'inventory_queue.jsonl','w'));local seeded={}
local function word(a) return read(a)|(read(a+1)<<8) end
local function queue(stage,hook)
 if frame<53170 then return end
 local jobs={};for i=0,math.min(read(0x6b),64)-2,2 do
 jobs[#jobs+1]=string.format('{"slot":%d,"dest":%d,"size":%d,"mode":%d,"source":%d,"bank_word":%d}',i,word(0x460+i),word(0x560+i),word(0x4a0+i),word(0x4e0+i)|((read(0x520+i))<<16),word(0x520+i))
 end
 qlog:write(string.format('{"frame":%d,"stage":"%s","hook":%d,"generation":%d,"count":%d,"jobs":[%s]}\n',frame,stage,hook,read(0x0e),read(0x6b),table.concat(jobs,',')));qlog:flush()
end
local function seed(kind)
 if seeded[kind] or frame<53170 then return end
 if kind>0 then
  local active=read(0x187f)==0x0a or read(0x187f)==0x0c
  for i=0,math.min(read(0x1888),16)-1 do local m=read(0x1889+i);active=active or m==0x0a or m==0x0c end
  if not active then return end
 end
 seeded[kind]=true
 local old=(kind==0) and 16757265 or 16749073
 if read(0x1800)&1~=0 then old=old-4096 end
 local n=read(0x6b);assert(n<=62,'No room for diagnostic font queue fixture')
 local function put(a,v) emu.write(a,v&255,emu.memType.snesDebug);emu.write(a+1,(v>>8)&255,emu.memType.snesDebug) end
 put(0x460+n,0x7000);put(0x560+n,0x1000);put(0x4a0+n,0x1801);put(0x4e0+n,old&65535);put(0x520+n,0x8000|(old>>16));emu.write(0x6b,n+2,emu.memType.snesDebug)
 queue('seed',0)
end
local function dma(address,value)
 if frame<53170 then return end
 for ch=0,7 do if value&(1<<ch)~=0 then
 local p=0x4300+ch*16;local src=word(p+2)|(read(p+4)<<16);local size=word(p+5)
 if src>>16==0xff and size==0x1000 then
 qlog:write(string.format('{"frame":%d,"stage":"dma","source":%d,"size":%d}\n',frame,src,size));qlog:flush()
 end end end
end
for _,base in ipairs({0x000000,0x800000,0x820000}) do emu.addMemoryCallback(dma,emu.callbackType.write,base+0x420b,base+0x420b) end
emu.addMemoryCallback(function() seed(0);queue('enter',8579492) end,emu.callbackType.exec,8579492)
emu.addMemoryCallback(function() queue('leave',8579492) end,emu.callbackType.exec,16761614)
emu.addMemoryCallback(function() seed(1);queue('enter',8552598) end,emu.callbackType.exec,8552598)
emu.addMemoryCallback(function() queue('leave',8552598) end,emu.callbackType.exec,16761915)
emu.addMemoryCallback(function() seed(2);queue('enter',8553034) end,emu.callbackType.exec,8553034)
emu.addMemoryCallback(function() queue('leave',8553034) end,emu.callbackType.exec,16762217)

local ending_saved=false
emu.addMemoryCallback(function()
 if frame>=54400 and not ending_saved then
  ending_saved=true;local f=assert(io.open(root..'route.state','wb'));f:write(emu.createSavestate());f:close()
  local g=assert(io.open(root..'route_frame.txt','w'));g:write(tostring(frame));g:close()
 end
end,emu.callbackType.exec,0x00ff77)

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
 if frame>=0 and n>0 and n<=32768 then
  local f=assert(io.open(root..string.format('decoded_%06X_%06X.bin',source,dest),'wb'));local out={}
  for i=0,n-1 do out[#out+1]=string.char(read(dest+i)) end;f:write(table.concat(out));f:close()
 end
end
emu.addMemoryCallback(codecStart,emu.callbackType.exec,0x80ae30)
emu.addMemoryCallback(codecEnd,emu.callbackType.exec,0x80ae41)

local menu_sent_at=nil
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
local saved=false
local loaded=false
local inventory_seeded=false
emu.addMemoryCallback(function()
 if not loaded then
  loaded=true
  local q=assert(io.open('C:/Users/UniKennY/Documents/Codex/2026-12-01/on-x20/work/emulation/alpha25_cave_center_up/route.state',"rb"));local data=q:read("*a");q:close()
  emu.loadSavestate(data);frame=52340;return
 end
 if not inventory_seeded then
  inventory_seeded=true
  -- Diagnostic WRAM fixture matching native 82:E4A7 layout, not a game patch.
  local items={0x78,0x52,0x53,0x61,0x65,0x70,0x72,0x78}
  emu.write(0x7e1c30,#items,emu.memType.snesDebug);emu.write(0x7e1c31,#items,emu.memType.snesDebug)
  for i,item in ipairs(items) do
   emu.write(0x7e1c36+i-1,item,emu.memType.snesDebug)
   emu.write(0x7e1cae+i-1,0,emu.memType.snesDebug);emu.write(0x7e1c4a+i-1,item,emu.memType.snesDebug);emu.write(0x7e1cc2+i-1,0,emu.memType.snesDebug)
  end
 end
 if frame>=53170 and not saved and (read(0x18c0)&1)==0 then
  saved=true
  local p=assert(io.open(root.."world.state","wb"));p:write(emu.createSavestate());p:close()
  local q=assert(io.open(root.."world_state_frame.txt","w"));q:write(tostring(frame));q:close()
 end
end,emu.callbackType.exec,0x00ff77)
local function capture(n)
 local size=emu.getScreenSize(); local pixels=emu.getScreenBuffer()
 local p=assert(io.open(root..string.format("frame%05d.ppm",n),"wb"))
 p:write("P6\n"..size.width.." "..size.height.."\n255\n")
 local rows={}
 for _,v in ipairs(pixels) do rows[#rows+1]=string.char((v>>16)&255,(v>>8)&255,v&255) end
 p:write(table.concat(rows));p:close()
end
emu.addEventCallback(function()
 local buttons={a=(frame>2500 and frame%90<4),start=((frame>500 and frame<550) or (frame>1000 and frame<2500 and frame%300<4)),b=false,x=false,y=false,up=false,down=false,left=false,right=false,select=false,l=false,r=false}
 if frame>=53170 then
  local active=(read(0x18c0)&1)~=0
  if not active and not menu_sent_at then menu_sent_at=frame end
  buttons.a=active and frame%30<4
  buttons.x=menu_sent_at~=nil and frame-menu_sent_at<4
  buttons.start=false
  if menu_sent_at then buttons.a=frame>=menu_sent_at+120 and frame<menu_sent_at+124 end
if menu_sent_at then local t=frame-menu_sent_at; buttons.a=buttons.a or (t>=240 and t<244) end
 end
 for key,_ in pairs(buttons) do buttons[key]=false end;local active=(read(0x7e18c0)&1)~=0;buttons.a=active and frame%30<4;;if frame>=53170 then for key,_ in pairs(buttons) do buttons[key]=false end;local t=frame-53170;buttons.x=(t>=0 and t<2);buttons.a=(t>=120 and t<124) or (t>=240 and t<244);buttons.b=(t>=360 and t<364) or (t>=480 and t<484) or (t>=600 and t<604);buttons.down=false;buttons.right=false end;emu.setInput(buttons,0)
 if frame==1 then for k,v in pairs(emu.getInput(0)) do state:write(k.."="..tostring(v).."\n") end;state:flush() end
end,emu.eventType.inputPolled)
emu.addEventCallback(function()
 frame=frame+1
 if frame==54410 then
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

 if frame%100==0 then
  local items={};local flags={};local blue={}
  for i=0,19 do
   items[#items+1]=string.format("%02X",read(0x7e1c36+i))
   flags[#flags+1]=string.format("%02X",read(0x7e1cae+i))
   blue[#blue+1]=string.format("%02X",read(0x7e1c4a+i))
  end
  inventory:write(string.format("%d\t%d\t%s\t%s\t%d\t%s\n",frame,read(0x7e1c30),table.concat(items),table.concat(flags),read(0x7e1c31),table.concat(blue)));inventory:flush()
 end
 if frame%600==0 or (frame>=52170 and frame%100==0) or frame==54400 then capture(frame);f:flush() end
 if frame==54420 then
  f:close();state:close();codec:close();inventory:close()
  local p=assert(io.open(root.."complete.txt","w"));p:write(tostring(frame));p:close()
  emu.stop(0)
 end
end,emu.eventType.endFrame)
