-- Treasure Hunter G: trace the runtime text bank and event pointer context.
-- Load the ROM and a savestate near an NPC interaction in Mesen, then run this script.
-- Output: event_pointer_reader.tsv and event_pointer_setup.tsv in Mesen's working directory.

local reader = assert(io.open("event_pointer_reader.tsv", "w"))
local setup = assert(io.open("event_pointer_setup.tsv", "w"))
reader:write("frame\tpc\tk\tdbr\ta\tx\ty\td\tsp\ttext_ptr\teffective\t18c1\t18c2\t18c3\t18c7\t18c8\t1b48\t3b\t3c\t3d\t3e\t3f\t40\traw32\n")
setup:write("frame\tpc\ttext_ptr_18c\t18c7\t18c8\t1b48\t1b49\t3b\t3c\t3d\t3e\t3f\t40\n")
local frame = 0

local function read(a)
  return emu.read(a & 0xFFFFFF, emu.memType.snesDebug)
end

local function state_pc(s)
  return (((s["cpu.k"] or 0) & 0xFF) << 16) | ((s["cpu.pc"] or 0) & 0xFFFF)
end

local function raw_hex(address, count)
  local out = {}
  for i = 0, count - 1 do
    out[#out + 1] = string.format("%02X", read(address + i))
  end
  return table.concat(out)
end

local function long24(a)
  return read(a) | (read(a + 1) << 8) | (read(a + 2) << 16)
end

emu.addMemoryCallback(function()
  local s = emu.getState()
  local ptr = long24(0x50)
  local y = (s["cpu.y"] or 0) & 0xFF
  local effective = (ptr + y) & 0xFFFFFF
  local pc = state_pc(s)
  local dbr = s["cpu.db"] or s["cpu.dbr"] or 0
  reader:write(string.format(
    "%d\t%06X\t%02X\t%02X\t%04X\t%04X\t%04X\t%04X\t%04X\t%06X\t%06X\t%02X\t%02X\t%02X\t%02X\t%02X\t%02X\t%02X\t%02X\t%02X\t%02X\t%02X\t%s\n",
    frame, pc, s["cpu.k"] or 0, dbr, s["cpu.a"] or 0, s["cpu.x"] or 0,
    s["cpu.y"] or 0, s["cpu.d"] or 0, s["cpu.sp"] or 0, ptr, effective,
    read(0x18C1), read(0x18C2), read(0x18C3), read(0x18C7), read(0x18C8),
    read(0x7E1B48), read(0x3B), read(0x3C), read(0x3D), read(0x3E),
    read(0x3F), read(0x40), raw_hex(effective, 32)
  ))
  reader:flush()
end, emu.callbackType.exec, 0x84E3B8)

emu.addMemoryCallback(function()
  local s = emu.getState()
  local ptr = long24(0x18C1)
  setup:write(string.format(
    "%d\t%06X\t%06X\t%02X\t%02X\t%02X\t%02X\t%02X\t%02X\t%02X\t%02X\t%02X\t%02X\n",
    frame, state_pc(s), ptr, read(0x18C7), read(0x18C8), read(0x7E1B48),
    read(0x7E1B49), read(0x3B), read(0x3C), read(0x3D), read(0x3E),
    read(0x3F), read(0x40)
  ))
  setup:flush()
end, emu.callbackType.exec, 0x84E30D)

emu.addEventCallback(function()
  frame = frame + 1
end, emu.eventType.endFrame)
