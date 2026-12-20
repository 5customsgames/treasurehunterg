local id=@ID
local frame,loaded,old,at=0,false,nil,nil
local mem=emu.memType.snesDebug
local function read(a) return emu.read(a,mem) end
local function log(s) print("A48 "..frame.." "..s) end
local function hook(a,f) emu.addMemoryCallback(f,emu.callbackType.exec,a) end
hook(0x00ff77,function()
 if not loaded then
  loaded=true
  local q=assert(io.open("@STATE","rb"))
  local data=q:read("*a");q:close()
  emu.loadSavestate(data);frame=51930;log("load "..emu.getState()["ppu.frameCount"])
 end
end)
hook(0x84f7a1,function()
 old=read(0x7e1b48)
 log(string.format("battle %02X",old))
 if id>=0 then emu.write(0x7e1b48,id,mem) end
end)
hook(0x84f7a5,function()
 log(string.format("selected %02X %04X",read(0x7e1b48),read(0x18c1)+256*read(0x18c2)))
 if id>=0 then emu.write(0x7e1b48,old,mem) end
end)
local seen={}
emu.addMemoryCallback(function(a,v)
 if at and not seen[a] then
  seen[a]=true
  if a==atpc then log(string.format("read %06X %02X",a,v)) end
 end
end,emu.callbackType.read,0x84f894,0x84fcd0,mem)
hook(0x84f7bb,function()
 at=frame;atpc=0x840000+read(0x18c1)+256*read(0x18c2)
 log(string.format("render %02X %02X%02X%02X",read(0x7e1b48),read(0x18c3),read(0x18c2),read(0x18c1)))
end)
emu.addEventCallback(function()
 emu.setInput({up=frame>=51930 and frame<52340 and (read(0x7e18c0)&1)==0,a=(read(0x7e18c0)&1)~=0 and frame%30<4},0)
end,emu.eventType.inputPolled)
emu.addEventCallback(function()
 frame=frame+1
 if at and frame-at==80 then
  local size=emu.getScreenSize()
  local p=assert(io.open("@OUT/"..(frame-at)..".ppm","wb"))
  p:write("P6\n"..size.width.." "..size.height.."\n255\n")
  local rows={}
  for _,v in ipairs(emu.getScreenBuffer()) do rows[#rows+1]=string.char((v>>16)&255,(v>>8)&255,v&255) end
  p:write(table.concat(rows));p:close()
 end
 if frame>=53150 or (at and frame-at>=150) then log("end");emu.stop(0) end
end,emu.eventType.endFrame)
