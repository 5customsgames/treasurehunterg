-- Alpha45 runtime probe for Mesen 2.2.1.
-- Headless: Mesen --testRunner --enableStdout --snes.port1.type=SnesController --timeout=30 mesen_alpha45_runtime_probe.lua treasure_en.sfc
-- 80:AE66 is a generic long-pointer ROM-data reader, not a dialogue-only routine.
local frame, readerExecs, oldReaderExecs, oldSetupExecs = 0, 0, 0, 0
local counts = { D061AB6 = 0, D1A53BA = 0, D1B538C = 0, D2DB3C7 = 0 }
local function read(a) return emu.read(a & 0xFFFFFF, emu.memType.snesDebug) end
local function pc(s) return (((s["cpu.k"] or 0) & 0xFF) << 16) | ((s["cpu.pc"] or 0) & 0xFFFF) end
local info = emu.getRomInfo()
local sha1 = string.upper(tostring(info.fileSha1Hash or ""))
print("MESEN_ALPHA45_START rom=" .. tostring(info.name) .. " sha1=" .. sha1)
local ranges = {
 { id="D061AB6", start=0x8C9AB5, finish=0x8C9ABE },
 { id="D1A53BA", start=0xB4D3B9, finish=0xB4D3BC },
 { id="D1B538C", start=0xB6D38B, finish=0xB6D395 },
 { id="D2DB3C7", start=0xDBB3C6, finish=0xDBB3D2 },
}
for _, r in ipairs(ranges) do
 for address=r.start,r.finish do
  local target,id=address,r.id
  emu.addMemoryCallback(function(actual,value)
   counts[id]=counts[id]+1
   local s=emu.getState()
   print(string.format("CANDIDATE_READ frame=%d id=%s address=%06X value=%02X pc=%06X",frame,id,actual,value,pc(s)))
  end,emu.callbackType.read,target,-1,emu.memType.snesDebug)
 end
end
emu.addMemoryCallback(function() oldReaderExecs=oldReaderExecs+1 end,emu.callbackType.exec,0x84E3B8)
emu.addMemoryCallback(function() oldSetupExecs=oldSetupExecs+1 end,emu.callbackType.exec,0x84E30D)
emu.addMemoryCallback(function() readerExecs=readerExecs+1 end,emu.callbackType.exec,0x80AE66)
emu.addEventCallback(function()
 frame=frame+1
 if frame==180 then emu.setInput({start=true},0,0) end
 if frame==184 then emu.setInput({},0,0) end
 if frame==360 then emu.setInput({a=true},0,0) end
 if frame==364 then emu.setInput({},0,0) end
 if frame==720 then emu.setInput({start=true},0,0) end
 if frame==724 then emu.setInput({},0,0) end
 if frame==1080 then emu.setInput({a=true},0,0) end
 if frame==1084 then emu.setInput({},0,0) end
 if frame>=1800 then
  local s=emu.getState()
  print(string.format("MESEN_ALPHA45_SUMMARY frames=%d console=%s region=%s generic_reader_execs=%d old_84E3B8=%d old_84E30D=%d D061AB6=%d D1A53BA=%d D1B538C=%d D2DB3C7=%d",
   frame,tostring(s.consoleType),tostring(s.region),readerExecs,oldReaderExecs,oldSetupExecs,
   counts.D061AB6,counts.D1A53BA,counts.D1B538C,counts.D2DB3C7))
  if sha1=="BF23C193159C89DFEE1CABC6C1B81CC3289E6805" and s.consoleType=="Snes" then emu.stop(0) else emu.stop(2) end
 end
end,emu.eventType.endFrame)
