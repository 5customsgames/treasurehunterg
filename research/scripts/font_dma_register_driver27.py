from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');needle="if 'font_queue_trace' in sys.argv:";block='''if 'font_dma_register_trace' in sys.argv:
 script=script.replace('local seen={}',r"""local seen={}
local dq=assert(io.open(root..'font_dma_registers.tsv','w'))
local function transfer(address,value)
 if frame<53400 or frame>53430 then return end
 local st=emu.getState()
 for ch=0,7 do
  if value&(1<<ch)~=0 then
   local p=0x4300+ch*16;local src=read(p+2)|(read(p+3)<<8)|(read(p+4)<<16);local size=read(p+5)|(read(p+6)<<8)
   dq:write(string.format('%d PC%02X%04X CH%d SRC%06X SIZE%04X\\n',frame,st['cpu.k'],st['cpu.pc'],ch,src,size));dq:flush()
  end
 end
end
for _,base in ipairs({0x000000,0x800000,0x820000}) do emu.addMemoryCallback(transfer,emu.callbackType.write,base+0x420b,base+0x420b) end
""")
''';assert needle in s;s=s.replace(needle,block+needle);p.write_text(s,encoding='utf-8')
