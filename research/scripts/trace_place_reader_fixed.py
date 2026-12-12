from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');s=s.replace("in ('place_probe','corridor_probe'):","in ('place_probe','corridor_probe','load_title'):")
s=s.replace("emu.addMemoryCallback(placeRead,emu.callbackType.read,0x48f2a7,0x48f3ff)","emu.addMemoryCallback(placeRead,emu.callbackType.read,0x48f2a7,0x48f3ff)\nemu.addMemoryCallback(placeRead,emu.callbackType.read,0x2472a7,0x2473ff,emu.cpuType.snes,emu.memType.snesPrgRom)")
anchor="if len(sys.argv)>8 and sys.argv[8]=='save_dump':"
# Add once, before the existing dump hooks.
pos=s.index(anchor);s=s[:pos]+"if len(sys.argv)>8 and sys.argv[8]=='load_game':\n script=script.replace('buttons.a=frame>=1900 and frame<1904', 'buttons.a=(frame>=1900 and frame<1904) or (frame>=2500 and frame<2504)')\n"+s[pos:]
p.write_text(s,encoding='utf-8')
