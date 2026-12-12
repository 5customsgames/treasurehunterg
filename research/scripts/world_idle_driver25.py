from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8').replace("'world_down_right')", "'world_down_right','world_idle')").replace("for key in direction.split('_'))", "for key in direction.split('_') if key!='idle')");p.write_text(s,encoding='utf-8')
