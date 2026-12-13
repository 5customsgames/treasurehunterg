
local root='C:/Users/UniKennY/Documents/ChatGPT/Translation/work/emulation/alpha28_announcements_compiled255/'
local f=assert(io.open(root.."trace.tsv","w"))
local state=assert(io.open(root.."inputs.txt","w"))
local frame=0
local function read(a) return emu.read(a,emu.memType.snesDebug) end
local seen={}
local cr=assert(io.open(root..'announcement_center_registers.jsonl','w'));local before=nil
local function snap()
 local st=emu.getState();local dp='';for i=0,127 do dp=dp..string.format('%02X',read(i)) end
 return {a=st['cpu.a'],x=st['cpu.x'],y=st['cpu.y'],p=st['cpu.ps'],dbr=st['cpu.dbr'],sp=st['cpu.sp'],dp=dp}
end
emu.addMemoryCallback(function() before=snap() end,emu.callbackType.exec,16762487)
emu.addMemoryCallback(function()
 if not before then return end;local after=snap();local ok=true;for key,value in pairs(before) do ok=ok and value==after[key] end
 local ptr=read(0x18c1)|(read(0x18c2)<<8)|(read(0x18c3)<<16)
 cr:write(string.format('{"frame":%d,"pointer":%d,"preserved":%s,"column":%d}\n',frame,ptr,tostring(ok),read(0x18c9)));cr:flush();before=nil
end,emu.callbackType.exec,16762558)

local af=assert(io.open(root..'battle_announcements.jsonl','w'))
emu.addMemoryCallback(function()
 if frame<51900 or frame>53150 then return end
 local ptr=read(0x18c1)|(read(0x18c2)<<8)|(read(0x18c3)<<16);if ptr==8714408 then emu.write(0x7e01f3,255,emu.memType.snesDebug) end;local st=emu.getState();local data=''
 for i=0x18c0,0x18df do data=data..string.format('%02X',read(i)) end
 af:write(string.format('{"frame":%d,"stage":"entry","pointer":%d,"level":%d,"state_hex":"%s","sp":%d}\n',frame,ptr,read(0x1f3),data,st['cpu.sp']));af:flush()
end,emu.callbackType.exec,0x84e30d)
local function source_read(address,value)
 if frame<51900 or frame>53150 then return end
 local st=emu.getState();af:write(string.format('{"frame":%d,"stage":"read","address":%d,"pc":%d,"value":%d}\n',frame,address,(st['cpu.k']<<16)|st['cpu.pc'],value));af:flush()
end
emu.addMemoryCallback(source_read,emu.callbackType.read,0x84f7c0,0x84f7cf)
emu.addMemoryCallback(source_read,emu.callbackType.read,0x84f894,0x84f8a7)

local ending_saved=false
emu.addMemoryCallback(function()
 if frame>=53100 and not ending_saved then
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

local route_saved=false
emu.addMemoryCallback(function()
 if frame>=53110 and not route_saved then
  route_saved=true
  local data=emu.createSavestate()
  local q=assert(io.open(root..'route.state','wb'));q:write(data);q:close()
  local p=assert(io.open(root..'route_frame.txt','w'));p:write(tostring(frame));p:close()
 end
end,emu.callbackType.exec,0x00ff77)

local places=assert(io.open(root..'place_reads.tsv','w'))
places:write('frame\taddress\tpc\n');places:flush()
local function placeRead(address,value)
 local st=emu.getState();places:write(string.format('%d\t%06X\t%06X\n',frame,address,st['cpu.pc']));places:flush()
end
emu.addMemoryCallback(placeRead,emu.callbackType.read,0xc8f2a7,0xc8f3ff)
emu.addMemoryCallback(placeRead,emu.callbackType.read,0x48f2a7,0x48f3ff)
emu.addMemoryCallback(placeRead,emu.callbackType.read,0x2472a7,0x2473ff,emu.cpuType.snes,emu.memType.snesPrgRom)
emu.addMemoryCallback(placeRead,emu.callbackType.read,0x0a1bc3,0x0a1bd0,emu.cpuType.snes,emu.memType.snesPrgRom)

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
  local q=assert(io.open('C:/Users/UniKennY/Documents/Codex/2026-12-01/on-x20/work/emulation/alpha25_cave_junction_east/route.state',"rb"));local data=q:read("*a");q:close()
  emu.loadSavestate(data);frame=51930;return
 end
 
 if frame>=51930 and not saved and (read(0x18c0)&1)==0 then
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
 if frame>=51930 then
  local active=(read(0x18c0)&1)~=0
  if not active and not menu_sent_at then menu_sent_at=frame end
  buttons.a=active and frame%30<4
  buttons.x=false
  buttons.start=false
  
 end
 for key,_ in pairs(buttons) do buttons[key]=false end
 buttons.b=frame>=52030 and frame<52034
 buttons.right=frame>=22200 and frame<22240 and (read(0x18c0)&1)==0; buttons.down=((frame>=22240 and frame<22340) or (frame>=22450 and frame<22550)) and (read(0x18c0)&1)==0; buttons.left=frame>=22400 and frame<22450 and (read(0x18c0)&1)==0
 buttons.up=((frame>=26100 and frame<26140) or (frame>=26190 and frame<26250)) and (read(0x18c0)&1)==0; buttons.right=frame>=26140 and frame<26190 and (read(0x18c0)&1)==0; buttons.a=buttons.a or (frame>=26260 and frame<26264)
 if frame>=28100 then buttons.a=frame%90<4 end
 for key,_ in pairs(buttons) do buttons[key]=false end;local active=(read(0x7e18c0)&1)~=0;buttons.a=active and frame%30<4;;buttons.up=frame>=51930 and frame<52340 and (read(0x7e18c0)&1)==0;emu.setInput(buttons,0)
 if frame==1 then for k,v in pairs(emu.getInput(0)) do state:write(k.."="..tostring(v).."\n") end;state:flush() end
end,emu.eventType.inputPolled)
emu.addEventCallback(function()
 frame=frame+1
 if frame==53110 then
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

 if frame%600==0 or (frame>=51930 and frame%10==0) or frame==53100 then capture(frame);f:flush() end
 if frame==53120 then
  f:close();state:close();codec:close();places:close()
  local p=assert(io.open(root.."complete.txt","w"));p:write(tostring(frame));p:close()
  emu.stop(0)
 end
end,emu.eventType.endFrame)
