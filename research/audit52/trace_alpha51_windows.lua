-- Alpha52: trace runtime reads of the 35 Alpha51 event windows.
-- Mesen 2.x GUI. With an SRAM save, place the .srm beside the ROM using the
-- same basename, then start the ROM normally; the game should offer its slots.
-- The optional STATE path can instead load an .mss at the first 00:FF77 hook.
-- This uploaded SRAM has not yet been confirmed in-game to contain an Atlantis slot.
--
-- ROM file offsets are mapped to LoROM CPU addresses. 80:AE66 is logged only
-- as a generic ROM-data reader; a read hit is evidence of access, not proof
-- that the text was rendered. Pair hits with the captured screenshots.
local STATE = "" -- empty = use the ROM's automatically loaded .srm
local OUT = "@OUT"
local EXPECTED_US_SHA1 = "BF23C193159C89DFEE1CABC6C1B81CC3289E6805"

local windows = {
  {"D02FA6F", 195183, 42},
  {"D082A2B", 535083, 13}, {"D082A44", 535108, 19},
  {"D082A5E", 535134, 20},
  {"D087395", 553877, 25}, {"D087864", 555108, 29},
  {"D087886", 555142, 13}, {"D0878A1", 555169, 34},
  {"D087918", 555288, 41}, {"D087946", 555334, 36},
  {"D08796F", 555375, 29}, {"D087991", 555409, 30},
  {"D0879B4", 555444, 32}, {"D0879D9", 555481, 29},
  {"D087A02", 555522, 20},
  {"D08DB57", 580439, 6}, {"D08DB78", 580472, 21},
  {"D08DBA9", 580521, 18}, {"D08DBD6", 580566, 12},
  {"D09702D", 618541, 17}, {"D097045", 618565, 30},
  {"D0F0610", 984592, 6}, {"D0F062C", 984620, 5},
  {"D0FBB10", 1030928, 13}, {"D0FBDF9", 1031673, 6},
  {"D0FBE4F", 1031759, 6},
  {"D1928FA", 1648890, 8}, {"D1929D1", 1649105, 8},
  {"D192E66", 1650278, 8}, {"D192EC8", 1650376, 5},
  {"D192F20", 1650464, 7}, {"D19308B", 1650827, 8},
  {"D194489", 1655945, 5}, {"D1944F8", 1656056, 8},
  {"D194974", 1657204, 8},
}

local mem = emu.memType.snesDebug
local frame, loaded, readerExecs = 0, false, 0
local hits, pendingShots = {}, {}
local log = assert(io.open(OUT .. "/alpha51_runtime.tsv", "w"))
log:write("frame\tid\tcpu_address\tvalue\tpc\treader_ptr\treader_y\n")
local function read(a) return emu.read(a & 0xFFFFFF, mem) end
local function statepc(s)
  return (((s["cpu.k"] or 0) & 0xFF) << 16) | ((s["cpu.pc"] or 0) & 0xFFFF)
end
local function cpuAddress(offset)
  local bank = 0x80 + math.floor(offset / 0x8000)
  local addr = 0x8000 + (offset % 0x8000)
  return (bank << 16) | addr
end
local function long24(a)
  return read(a) | (read(a + 1) << 8) | (read(a + 2) << 16)
end
local function screenshot(id)
  local size = emu.getScreenSize()
  local f = assert(io.open(OUT .. "/" .. id .. ".ppm", "wb"))
  f:write("P6\n" .. size.width .. " " .. size.height .. "\n255\n")
  local pixels = {}
  for _,v in ipairs(emu.getScreenBuffer()) do
    pixels[#pixels+1] = string.char((v >> 16) & 255, (v >> 8) & 255, v & 255)
  end
  f:write(table.concat(pixels)); f:close()
end

local info = emu.getRomInfo()
local sha = string.upper(tostring(info.fileSha1Hash or ""))
print("ALPHA51_TRACE_START rom=" .. tostring(info.name) .. " sha1=" .. sha)
if sha ~= EXPECTED_US_SHA1 then
  print("ALPHA51_TRACE_WARNING expected the exact US source ROM SHA1; continue only if this is the intended compatible build.")
end

for _,w in ipairs(windows) do
  local id, offset, length = w[1], w[2], w[3]
  local first, last = cpuAddress(offset), cpuAddress(offset + length - 1)
  hits[id] = 0
  local wid = id
  emu.addMemoryCallback(function(address, value)
    hits[wid] = hits[wid] + 1
    local s = emu.getState()
    local ptr = long24(0x3E)
    local y = (s["cpu.y"] or 0) & 0xFFFF
    log:write(string.format("%d\t%s\t%06X\t%02X\t%06X\t%06X\t%04X\n",
      frame, wid, address, value, statepc(s), ptr, y))
    log:flush()
    if hits[wid] == 1 then pendingShots[wid] = frame + 45 end
  end, emu.callbackType.read, first, last, mem)
end

emu.addMemoryCallback(function()
  readerExecs = readerExecs + 1
end, emu.callbackType.exec, 0x80AE66)

if STATE ~= "" then
  emu.addMemoryCallback(function()
    if loaded then return end
    loaded = true
    local f = assert(io.open(STATE, "rb"))
    local data = f:read("*a"); f:close()
    emu.loadSavestate(data)
    frame = 0
    print("ALPHA51_STATE_LOADED")
  end, emu.callbackType.exec, 0x00FF77)
else
  loaded = true
  print("ALPHA51_SRAM_MODE: use the .srm sidecar loaded by Mesen; no savestate injected.")
end

emu.addEventCallback(function()
  frame = frame + 1
  for id,at in pairs(pendingShots) do
    if frame >= at then
      local ok,err = pcall(screenshot,id)
      print("ALPHA51_SCREENSHOT id=" .. id .. " ok=" .. tostring(ok) .. " err=" .. tostring(err))
      pendingShots[id] = nil
    end
  end
end, emu.eventType.endFrame)

emu.addEventCallback(function()
  local n = 0
  for _,v in pairs(hits) do if v > 0 then n = n + 1 end end
  print("ALPHA51_TRACE_SUMMARY frames=" .. frame .. " windows_hit=" .. n ..
    "/35 generic_reader_execs=" .. readerExecs)
  for _,w in ipairs(windows) do
    local id = w[1]
    if hits[id] > 0 then print("ALPHA51_HIT " .. id .. " reads=" .. hits[id]) end
  end
  log:close()
end, emu.eventType.scriptEnded)
