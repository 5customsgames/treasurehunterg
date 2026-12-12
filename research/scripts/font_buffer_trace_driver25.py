from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');needle="if 'font_upload_trace' in sys.argv:";block='''if 'font_buffer_trace' in sys.argv:
 script=script.replace('source=pointer(0x3e);dest=pointer(0x47)',r"""source=pointer(0x3e);dest=pointer(0x47)
 if source==0xdbae1f and frame>24000 then
  local f=assert(io.open(root..'font_work_buffer.bin','wb'));local out={}
  for i=0,16383 do out[#out+1]=string.char(read(0x7e2000+i)) end;f:write(table.concat(out));f:close()
 end
""")
 script=script.replace('local seen={}',r"""local seen={}
local ft=assert(io.open(root..'font_descriptors.tsv','w'))
emu.addMemoryCallback(function()
 if frame<24000 or frame>24024 then return end
 local p=read(0x3b)|(read(0x3c)<<8)|(read(0x3d)<<16)
 ft:write(string.format('%d %06X ',frame,p));for i=0,10 do ft:write(string.format('%02X',read(p+i))) end;ft:write('\\n');ft:flush()
end,emu.callbackType.exec,0x80b5c9)
""")
''';assert needle in s;s=s.replace(needle,block+needle);p.write_text(s,encoding='utf-8')
