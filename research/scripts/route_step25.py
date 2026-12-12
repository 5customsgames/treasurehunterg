from pathlib import Path
import subprocess,sys
previous,name,direction,steps=sys.argv[1:];start=int((Path('work/emulation')/previous/'route_frame.txt').read_text());end=start+int(steps)+20
raise SystemExit(subprocess.call([sys.executable,'-X','utf8','work/run_mesen.py',name,'work/treasure_hunter_fr_alpha24_candidate.sfc',str(end),'corridor_probe',str(start),str(Path('work/emulation')/previous/'route.state'),str(start),'menu_codec','world_'+direction]))
