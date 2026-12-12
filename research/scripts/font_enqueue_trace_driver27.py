from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');needle="if 'font_dma_register_trace' in sys.argv:";block='''if 'font_enqueue_trace' in sys.argv:
 report=json.loads(Path(sys.argv[2]).with_suffix('.build.json').read_text());h=report['inventory_command_details']['hooks'][0];rawrom=Path(sys.argv[2]).read_bytes();pc=(h['body_cpu']>>16&127)*32768+(h['body_cpu']&32767);body=rawrom[pc:pc+h['bytes']];post=h['body_cpu']+body.index(bytes.fromhex('22c9b580'))+4
 code=r"""local seen={}
local en=assert(io.open(root..'font_enqueue.tsv','w'))
local function dump(stage)
 if frame<53400 or frame>53430 then return end
 local st=emu.getState();local p=read(0x3b)|(read(0x3c)<<8)|(read(0x3d)<<16)
 en:write(string.format('%d %s D%04X P%02X PTR%06X Q%02X ',frame,stage,st['cpu.d'],st['cpu.ps'],p,read(0x6b)))
 for i=0,10 do en:write(string.format('%02X',read(p+i))) end;en:write('\\n')
 for i=0,read(0x6b)-2,2 do en:write(string.format('Q%02X D%04X S%04X B%02X L%04X\\n',i,read(0x460+i)|(read(0x461+i)<<8),read(0x4e0+i)|(read(0x4e1+i)<<8),read(0x520+i),read(0x560+i)|(read(0x561+i)<<8))) end;en:flush()
end
emu.addMemoryCallback(function() dump('B5C9') end,emu.callbackType.exec,0x80b5c9)
"""
 code+=f"emu.addMemoryCallback(function() dump('AFTER') end,emu.callbackType.exec,{post})\\n"
 script=script.replace('local seen={}',code)
''';assert needle in s;s=s.replace(needle,block+needle);p.write_text(s,encoding='utf-8')
