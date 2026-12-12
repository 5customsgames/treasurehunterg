from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');anchor="lua=out/'run.lua';lua.write_text(script)";s=s.replace(anchor,"if len(sys.argv)>8 and sys.argv[8]=='name_codec':\n script=script.replace('if frame%600==0 or ',f'if frame=={frames-20} or frame%600==0 or ')\n"+anchor);p.write_text(s,encoding='utf-8')
