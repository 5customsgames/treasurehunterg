from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');needle="if 'inventory_dp_trace' in sys.argv:";block='''if 'inventory_exit_dp_trace' in sys.argv:
 hooks=json.loads(Path('work/inventory_exit_hooks27.json').read_text())
 code=r"""local seen={}
local ef=assert(io.open(root..'inventory_exit_dp.jsonl','w'));local pending={}
local function snapshot()
 local st=emu.getState();local data='';for i=0x3b,0x4c do data=data..string.format('%02X',read(i)) end
 return {sp=st['cpu.sp'],x=st['cpu.x'],y=st['cpu.y'],dbr=st['cpu.dbr'],a=st['cpu.a'],ps=st['cpu.ps'],dp=data}
end
local function leave(kind)
 local before=pending[kind];if not before then return end;pending[kind]=nil;local after=snapshot()
 local ok=before.sp==after.sp and before.x==after.x and before.y==after.y and before.dbr==after.dbr and before.a==after.a and before.ps==after.ps and before.dp==after.dp
 ef:write(string.format('{"frame":%d,"hook":%d,"preserved":%s,"sp":%d}\\n',frame,kind,tostring(ok),after.sp));ef:flush()
end
"""
 for h in hooks:
  code+=f"emu.addMemoryCallback(function() pending[{h['hook_cpu']}]=snapshot() end,emu.callbackType.exec,{h['hook_cpu']})\\n"
  code+=f"emu.addMemoryCallback(function() leave({h['hook_cpu']}) end,emu.callbackType.exec,{h['restored_cpu']})\\n"
 script=script.replace('local seen={}',code)
for option in sys.argv[9:]:
 if option.startswith('inventory_flow_'):
  flow=option.removeprefix('inventory_flow_');gate=int(sys.argv[5]);events={'x':[(0,2)],'a':[(120,124),(240,244)],'b':[],'down':[],'right':[]}
  if flow=='cancel':events['b']=[(360,364),(480,484)]
  elif flow=='give_cancel':events['right']=[(360,364)];events['a']+=[(480,484)];events['b']=[(600,604),(720,724),(840,844)]
  elif flow=='use':events['a']+=[(480,484),(600,604)];events['b']=[(840,844),(960,964),(1080,1084)]
  elif flow=='discard_cancel':events['down']=[(360,364)];events['right']=[(420,424)];events['a']+=[(480,484)];events['b']=[(600,604),(720,724),(840,844),(960,964)]
  else:raise ValueError('Unknown inventory flow')
  presses=';'.join('buttons.'+key+'='+(' or '.join(f'(t>={lo} and t<{hi})' for lo,hi in ranges) if ranges else 'false') for key,ranges in events.items())
  script=script.replace('emu.setInput(buttons,0)',f'if frame>={gate} then for key,_ in pairs(buttons) do buttons[key]=false end;local t=frame-{gate};{presses} end;emu.setInput(buttons,0)')
''';assert needle in s;s=s.replace(needle,block+needle);p.write_text(s,encoding='utf-8')
