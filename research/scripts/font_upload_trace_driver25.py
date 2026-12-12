from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');needle="if 'config_custom' in sys.argv:";block='''if 'font_upload_trace' in sys.argv:
 script=script.replace('local last=pointer(0x47);local n=last-dest',r"""local last=pointer(0x47);local n=last-dest
 if source==0xdf86e6 then
  local f=assert(io.open(root..'font_return.txt','w'));local st=emu.getState()
  for k,v in pairs(st) do if string.find(k,'cpu') then f:write(k..'='..tostring(v)..'\\n') end end
  for i=0,63 do f:write(string.format('%02X',read((st['cpu.sp']+i)&65535))) end;f:write('\\n')
  for i=0,127 do f:write(string.format('%02X',read(i))) end;f:write('\\n');f:close()
 end
""")
 script=script.replace('local seen={}',r"""local seen={}
local dma=assert(io.open(root..'font_dma.tsv','w'))
local function dmaWrite(address,value)
 if frame<24012 or frame>24024 then return end
 local st=emu.getState();dma:write(string.format('%d %06X %02X PC%02X%04X\\n',frame,address,value,st['cpu.k'],st['cpu.pc']));dma:flush()
end
emu.addMemoryCallback(dmaWrite,emu.callbackType.write,0x004300,0x00437f)
emu.addMemoryCallback(dmaWrite,emu.callbackType.write,0x00420b,0x00420b)
emu.addMemoryCallback(dmaWrite,emu.callbackType.write,0x002116,0x002117)
""")
''';assert needle in s;s=s.replace(needle,block+needle);p.write_text(s,encoding='utf-8')
