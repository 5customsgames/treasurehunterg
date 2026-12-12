from pathlib import Path
import sys
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_codec import pc_to_cpu
r=bytearray(Path('work/treasure_hunter_fr_alpha18_candidate.sfc').read_bytes());at=0x3f1000
# Same guarded native call; far WRAM flag avoids the CPU stack area.
code=bytes.fromhex('08c23048da5a8be230f47e7eabab aff0fe7f f00c a9008ff0fe7f a91f22e5c782 abc2307afa6828 8bf48484ababda5c11e384')
assert r[at:at+len(code)]==b'\xff'*len(code);assert r[0x2630d:0x26311]==bytes.fromhex('8b4babda')
r[at:at+len(code)]=code;r[0x2630d:0x26311]=b'\x5c'+pc_to_cpu(at).to_bytes(3,'little');Path('work/diagnostics/alpha18_combat_menu.sfc').write_bytes(r)
f=Path('work/run_mesen.py');s=f.read_text(encoding='utf-8');start=s.index("if len(sys.argv)>4 and sys.argv[4] in ('menu','skills_scan'");end=s.index(':',start);s=s[:end]+s[end:];head=s[start:end];assert "'combat_window'" not in head;s=s[:start]+head[:-1]+",'combat_window')"+s[end:]
a=s.index("if len(sys.argv)>4 and sys.argv[4]=='combat_window':");b=s.index("if len(sys.argv)>4 and sys.argv[4]=='fe_probe':",a)
s=s[:a]+'''if len(sys.argv)>4 and sys.argv[4]=='combat_window':
 script=script.replace('local seen={}', 'local seen={}\\nlocal window_armed=false\\nlocal windowlog=assert(io.open(root..\"window_state.tsv\",\"w\"))')
 script=script.replace('emu.setInput(buttons,0)', 'if frame>=14500 and not window_armed then window_armed=true; emu.write(0x7ffef0,1,emu.memType.snesDebug); emu.write(0x7e192c,0xff,emu.memType.snesDebug); emu.write(0x7e192d,0xff,emu.memType.snesDebug) end\\n emu.setInput(buttons,0)')
 script=script.replace('frame%600==0 or (frame>=3000 and frame%100==0)', 'frame%600==0 or (frame>=14000 and frame%10==0)')
 script=script.replace('frame=frame+1', 'frame=frame+1\\n if frame>=14450 then windowlog:write(string.format(\"%d %02X %02X %02X %02X\\\\n\",frame,read(0x7ffef0),read(0x7e18b4),read(0x7e18b5),read(0x7e18ba)));windowlog:flush() end')
 script=script.replace('f:close();state:close()', 'f:close();state:close();windowlog:close()')
'''+s[b:];f.write_text(s,encoding='utf-8')
