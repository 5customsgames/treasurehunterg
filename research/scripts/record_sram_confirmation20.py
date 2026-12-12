from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');start=s.index("if len(sys.argv)>8 and sys.argv[8]=='confirmation_no':");end=s.index("if len(sys.argv)>8 and sys.argv[8]=='load_game':",start)
s=s[:start]+'''if len(sys.argv)>8 and sys.argv[8] in ('confirmation_no','confirmation_yes'):
 if sys.argv[8]=='confirmation_no':
  script=script.replace('emu.setInput(buttons,0)', 'if frame>=28490 and frame<28494 then buttons.down=true end\\n emu.setInput(buttons,0)')
 script=script.replace('emu.setInput(buttons,0)', 'if frame>=28534 then buttons.a=false end\\n emu.setInput(buttons,0)')
 script=script.replace('frame=frame+1',r"""frame=frame+1
 if frame==28100 or frame==28700 then
  local f=assert(io.open(root..string.format('sram_%d.bin',frame),'wb'));local out={}
  for i=0,8191 do out[#out+1]=string.char(emu.read(i,emu.memType.snesSaveRam)) end
  f:write(table.concat(out));f:close()
 end
""")
''' +s[end:]
# A caption dump uses the existing capture logic but keeps the boot inputs.
anchor="if len(sys.argv)>8 and sys.argv[8]=='save_dump':\n script=script.replace('emu.setInput(buttons,0)', 'buttons.a=false;buttons.x=false;buttons.up=false;buttons.down=false;buttons.right=false;buttons.left=false\\n emu.setInput(buttons,0)')"
assert anchor in s;s=s.replace(anchor,"if len(sys.argv)>8 and sys.argv[8] in ('save_dump','caption_codec'):\n if sys.argv[8]=='save_dump':\n  script=script.replace('emu.setInput(buttons,0)', 'buttons.a=false;buttons.x=false;buttons.up=false;buttons.down=false;buttons.right=false;buttons.left=false\\n emu.setInput(buttons,0)')")
s=s.replace("if len(sys.argv)>8 and sys.argv[8]=='save_dump':\n script=script.replace('frame==30010'", "if len(sys.argv)>8 and sys.argv[8] in ('save_dump','caption_codec'):\n script=script.replace('frame==30010'")
p.write_text(s,encoding='utf-8')
