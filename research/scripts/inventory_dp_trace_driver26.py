from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');needle="if 'inventory_to_config' in sys.argv or 'inventory_to_custom' in sys.argv:";block='''if 'inventory_dp_trace' in sys.argv:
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
 tracefile:write(string.format('{"frame":%d,"kind":"%s","same_dp":%s,"same_registers":%s,"same_control_flags":%s,"sp_before":%d,"sp_after":%d}\\n',frame,kind,tostring(before.dp==after.dp),tostring(regs),tostring(flags),before.sp,after.sp));tracefile:flush()
end
emu.addMemoryCallback(function() enter('inventory') end,emu.callbackType.exec,0x82e9a4)
emu.addMemoryCallback(function() leave('inventory') end,emu.callbackType.exec,0x82e9a9)
emu.addMemoryCallback(function() enter('config') end,emu.callbackType.exec,0x82d5d8)
emu.addMemoryCallback(function() leave('config') end,emu.callbackType.exec,0x82d5dd)
""")
''';assert needle in s;s=s.replace(needle,block+needle);p.write_text(s,encoding='utf-8')
