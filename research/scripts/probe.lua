local root="C:/Users/UniKennY/Documents/Codex/2026-12-01/on-x20/work/"
local function frame()
 local f=assert(io.open(root.."state.txt","w"))
 for k,v in pairs(emu.getState()) do f:write(k.."="..tostring(v).."\n") end
 f:close()
 local size=emu.getScreenSize()
 local pixels=emu.getScreenBuffer()
 local p=assert(io.open(root.."probe.ppm","wb"));p:write("P6\n"..size.width.." "..size.height.."\n255\n")
 for _,v in ipairs(pixels) do p:write(string.char((v>>16)&255,(v>>8)&255,v&255)) end
 p:close()
end
emu.addEventCallback(function()
 local ok,err=pcall(frame)
 if not ok then local f=io.open(root.."error.txt","w");if f then f:write(tostring(err));f:close() end end
 emu.stop(ok and 0 or 1)
end,emu.eventType.endFrame)
