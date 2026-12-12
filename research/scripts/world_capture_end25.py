from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');needle=" pressed=';'.join(f'buttons.{key}=not active' for key in direction.split('_'))";s=s.replace(needle,needle+"\n script=script.replace('if frame%600==0 or (frame>=3000 and frame%100==0) then',f'if frame=={frames-20} or frame%600==0 or (frame>=3000 and frame%100==0) then')");p.write_text(s,encoding='utf-8')
