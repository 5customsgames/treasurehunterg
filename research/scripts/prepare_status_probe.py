from pathlib import Path
f=Path('work/extract_status_research.py');s=f.read_text(encoding='utf-8-sig').replace('range(0x2f567,0x2f5e9,2)','range(0x2f565,0x2f5e9,2)').replace("'table_offset':0x2f567","'table_offset':0x2f565").replace('65 consecutive','66 consecutive');f.write_text(s,encoding='utf-8')
f=Path('work/run_mesen.py');s=f.read_text(encoding='utf-8');needle="if len(sys.argv)>4 and sys.argv[4]=='auto':";assert needle in s;s=s.replace(needle,"if len(sys.argv)>4 and sys.argv[4] in ('auto','status_probe'):")
pos=s.index("lua=out/'run.lua'")
insert='''if len(sys.argv)>4 and sys.argv[4]=='status_probe':
 script=script.replace('local seen={}',r"""local seen={}
local status=assert(io.open(root..'status_reads.tsv','w'))
status:write('frame\\taddress\\tpc\\ta\\tx\\ty\\n')
emu.addMemoryCallback(function(address,value)
 local st=emu.getState()
 status:write(string.format('%d\\t%06X\\t%06X\\t%04X\\t%04X\\t%04X\\n',frame,address,st['cpu.pc'],st['cpu.a'],st['cpu.x'],st['cpu.y']));status:flush()
end,emu.callbackType.read,0x85f565,0x85f5e8)
""")
 script=script.replace('f:close();state:close()', 'f:close();state:close();status:close()')
'''
s=s[:pos]+insert+s[pos:];f.write_text(s,encoding='utf-8')
