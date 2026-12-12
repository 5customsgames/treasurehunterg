from pathlib import Path
f=Path('work/run_mesen.py');s=f.read_text(encoding='utf-8');s=s.replace("if len(sys.argv)>4 and sys.argv[4]=='f818_probe':","if len(sys.argv)>4 and sys.argv[4] in ('f818_probe','f818_wide'):")
needle=" script=script.replace('emu.setInput(buttons,0)', 'if frame==2900 then emu.write(0x7e18df,0x61,emu.memType.snesDebug) end\\n emu.setInput(buttons,0)')"
assert needle in s;s=s.replace(needle,needle+"\n if sys.argv[4]=='f818_wide':script=script.replace('0x7e18df,0x61','0x7e18df,0x60')")
f.write_text(s,encoding='utf-8')
