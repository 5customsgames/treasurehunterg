from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');needle="if 'inventory_exit_dp_trace' in sys.argv:";block='''if 'font_queue_trace' in sys.argv:
 script=script.replace('local seen={}',r"""local seen={}
local qt=assert(io.open(root..'font_queue.tsv','w'))
emu.addMemoryCallback(function()
 if frame<53400 or frame>53430 then return end
 local n=read(0x6b)
 for i=0,n-2,2 do
  local dest=read(0x460+i)|(read(0x461+i)<<8);local size=read(0x560+i)|(read(0x561+i)<<8)
  local src=read(0x4e0+i)|(read(0x4e1+i)<<8)|(read(0x520+i)<<16)
  local mode=read(0x4a0+i)|(read(0x4a1+i)<<8)
  qt:write(string.format('%d %02X DEST%04X SIZE%04X SRC%06X MODE%04X\\n',frame,i,dest,size,src,mode));qt:flush()
 end
end,emu.callbackType.exec,0x80b65a)
""")
''';assert needle in s;s=s.replace(needle,block+needle);p.write_text(s,encoding='utf-8')
