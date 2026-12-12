from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');needle="if 'font_buffer_trace' in sys.argv:";block='''if 'battle_font_trace' in sys.argv:
 script=script.replace('local seen={}',r"""local seen={}
local ft=assert(io.open(root..'battle_font_descriptors.tsv','w'))
emu.addMemoryCallback(function()
 if frame<52000 then return end
 local p=read(0x3b)|(read(0x3c)<<8)|(read(0x3d)<<16)
 ft:write(string.format('%d %06X ',frame,p));for i=0,10 do ft:write(string.format('%02X',read(p+i))) end;ft:write('\\n');ft:flush()
 local size=read(p+3)|(read(p+4)<<8);local dest=read(p+5)|(read(p+6)<<8);local source=read(p+7)|(read(p+8)<<8)|(read(p+9)<<16)
 if dest>=0x6000 and dest<0x8000 and size>0 and size<=8192 then
  local f=assert(io.open(root..string.format('upload_%d_%06X_%04X.bin',frame,source,dest),'wb'));local out={}
  for i=0,size-1 do out[#out+1]=string.char(read(source+i)) end;f:write(table.concat(out));f:close()
 end
end,emu.callbackType.exec,0x80b5c9)
""")
''';assert needle in s;s=s.replace(needle,block+needle);p.write_text(s,encoding='utf-8')
