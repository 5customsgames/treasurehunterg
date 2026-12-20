local n,h=0,0
local function rd(a) return emu.read(a,emu.memType.snesDebug) end
local function ptr(a) return rd(a)+256*rd(a+1)+65536*rd(a+2) end
local function log(s) print("A47 "..s) end
log(tostring(emu.getRomInfo().fileSha1Hash))
emu.addMemoryCallback(function()
 local a=ptr(0x3e)
  if a==0xdbb3e7 then
  local s=""
  for i=0x7e2897,0x7e28ba do s=s..string.format("%02x",rd(i)) end
  log("WRAM "..s)
 end
 if a==0xdbae1f or (a>=0xdbb3c1 and a<=0xdbb3e7) then log(string.format("%d AE4B %06X -> %06X",n,a,ptr(0x47))) end
end,emu.callbackType.exec,0x80ae4b)
emu.addMemoryCallback(function()
 h=h+1
 if h<12 then log(string.format("%d E869 %06X",n,ptr(0x3e))) end
end,emu.callbackType.exec,0x84e869)
emu.addEventCallback(function()
 n=n+1
 if n==180 or n==720 then emu.setInput({start=true},0,0) end
 if n==360 or n==1080 then emu.setInput({a=true},0,0) end
 if n%180==4 then emu.setInput({},0,0) end
 if n==1800 then log("1800 hits="..h);emu.stop(0) end
end,emu.eventType.endFrame)

