from pathlib import Path
import sys,json,hashlib
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_codec import pc_to_cpu
src=Path('work/treasure_hunter_fr_alpha18_candidate.sfc');r=bytearray(src.read_bytes());at=0x3f1000
assert r[0x2630d:0x26311]==bytes.fromhex('8b4babda')
# Preserve 16-bit registers and DB/P. Guard uses a fixture-only WRAM flag.
code=bytearray.fromhex('08c23048da5a8be230f47e7eabab adfe1f f00c 9cfe1f a91f 22e5c782')
# Branch skips STZ(3), LDA(2), JSL(4): nine bytes.
idx=code.index(bytes.fromhex('f00c'));code[idx+1]=9
code+=bytes.fromhex('abc2307afa6828 8bf48484ababda5c11e384')
assert r[at:at+len(code)]==b'\xff'*len(code);r[at:at+len(code)]=code
r[0x2630d:0x26311]=b'\x5c'+pc_to_cpu(at).to_bytes(3,'little')
Path('work/diagnostics/alpha18_combat_window.sfc').write_bytes(r)
Path('work/diagnostics/alpha18_combat_window_fixture.json').write_text(json.dumps({'diagnostic_only':True,'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'hook':'84E30D first4bytes -> guarded wrapper, returns84E311','call':'82C7E5 A31 C030.message','scope':'Native combat message entry/window/task in opening world, not natural battle event','wrapper_hex':code.hex()},indent=2)+'\n')
f=Path('work/run_mesen.py');s=f.read_text(encoding='utf-8');pos=s.index("if len(sys.argv)>4 and sys.argv[4]=='fe_probe':")
s=s[:pos]+'''if len(sys.argv)>4 and sys.argv[4]=='combat_window':
 script=script.replace('emu.setInput(buttons,0)', 'if frame==2900 then emu.write(0x7e1ffe,1,emu.memType.snesDebug); emu.write(0x7e192c,0xff,emu.memType.snesDebug); emu.write(0x7e192d,0xff,emu.memType.snesDebug) end\\n emu.setInput(buttons,0)')
'''+s[pos:];f.write_text(s,encoding='utf-8')
