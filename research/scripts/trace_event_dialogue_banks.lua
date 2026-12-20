-- Treasure Hunter G Alpha45: interactive Mesen 2.x ROM-source pointer trace.
-- IMPORTANT: 80:AE66 is a GENERIC ROM-data reader, not dialogue-only.
-- Old guessed hooks 84:E3B8 / 84:E30D were not reached in the 1800-frame boot test.
-- Run in the Mesen GUI (IO is used here); use mesen_alpha45_runtime_probe.lua for headless CI.
-- Outputs event_pointer_reader.tsv and event_candidate_reads.tsv in Mesen's working folder.

local reader = assert(io.open("event_pointer_reader.tsv", "w"))
local accesses = assert(io.open("event_candidate_reads.tsv", "w"))
reader:write("frame\tpc\tsource_ptr_3e\ty\teffective\tmarker_offset\tterminator\traw32\n")
accesses:write("frame\tcandidate\taddress\tvalue\tpc\n")
local frame = 0
local lastPtr = -1

local function read(a)
  return emu.read(a & 0xFFFFFF, emu.memType.snesDebug)
end

local function state_pc(s)
  return (((s["cpu.k"] or 0) & 0xFF) << 16) | ((s["cpu.pc"] or 0) & 0xFFFF)
end

local function long24(a)
  return read(a) | (read(a + 1) << 8) | (read(a + 2) << 16)
end

local function raw_hex(address, count)
  local out = {}
  for i = 0, count - 1 do out[#out + 1] = string.format("%02X", read(address + i)) end
  return table.concat(out)
end

local function marker_info(ptr)
  for k = 0, 8 do
    if read(ptr + k) == 0x0F then
      for n = 1, 180 do
        local v = read(ptr + k + n)
        if v == 0xFE or v == 0xFF then return k, v end
      end
    end
  end
  return -1, 0
end

local candidates = {
  { id = "D061AB6", start = 0x8C9AB5, finish = 0x8C9ABE },
  { id = "D1A53BA", start = 0xB4D3B9, finish = 0xB4D3BC },
  { id = "D1B538C", start = 0xB6D38B, finish = 0xB6D395 },
  { id = "D2DB3C7", start = 0xDBB3C6, finish = 0xDBB3D2 },
}

for _, range in ipairs(candidates) do
  for address = range.start, range.finish do
    local target = address
    local id = range.id
    emu.addMemoryCallback(function(actualAddress, value)
      local s = emu.getState()
      accesses:write(string.format("%d\t%s\t%06X\t%02X\t%06X\n",
        frame, id, actualAddress, value, state_pc(s)))
      accesses:flush()
    end, emu.callbackType.read, target, -1, emu.memType.snesDebug)
  end
end

emu.addMemoryCallback(function()
  local s = emu.getState()
  local ptr = long24(0x3E)
  if ptr ~= lastPtr then
    lastPtr = ptr
    local y = (s["cpu.y"] or 0) & 0xFFFF
    local effective = (ptr + y) & 0xFFFFFF
    local marker, term = marker_info(ptr)
    reader:write(string.format("%d\t%06X\t%06X\t%04X\t%06X\t%d\t%02X\t%s\n",
      frame, state_pc(s), ptr, y, effective, marker, term, raw_hex(ptr, 32)))
    reader:flush()
  end
end, emu.callbackType.exec, 0x80AE66)

emu.addEventCallback(function()
  frame = frame + 1
end, emu.eventType.endFrame)
