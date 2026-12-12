from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');needle=" pressed=';'.join(f'buttons.{key}=not active' for key in direction.split('_'))";s=s.replace(needle,needle+"\n script=script.replace('then capture(frame);f:flush() end',f'or frame=={frames-20} then capture(frame);f:flush() end')");p.write_text(s,encoding='utf-8')
