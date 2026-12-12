from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');s=s.replace("'if frame>=28490 and frame<28494 then buttons.down=true end\\n emu.setInput(buttons,0)'", "'if frame>=28490 and frame<28494 then buttons.down=true end; if frame>=28534 then buttons.a=false end\\n emu.setInput(buttons,0)'")
anchor="if len(sys.argv)>8 and sys.argv[8]=='save_codec':";assert anchor in s;s=s.replace(anchor,"if len(sys.argv)>8 and sys.argv[8] in ('save_codec','caption_codec'):")
anchor="lua=out/'run.lua';lua.write_text(script)";assert anchor in s;s=s.replace(anchor,"if len(sys.argv)>8 and sys.argv[8]=='caption_codec':\n script=script.replace('frame>=28000 and n>0','frame>=0 and n>0')\n script=script.replace('emu.setInput(buttons,0)', 'if frame>=1800 then buttons.start=false;buttons.a=false end\\n emu.setInput(buttons,0)')\n"+anchor)
p.write_text(s,encoding='utf-8')
p=Path('outputs/treasure_hunter_fr/thg_editor.py');s=p.read_text(encoding='utf-8').replace('{len(raw)} caractères · {widths[0]} px · police graphique sans accents.',"Lignes : {', '.join(str(w) for w in widths)} px · police graphique sans accents.")
# The outer f-string uses double quotes, so the join's single quotes are valid.
p.write_text(s,encoding='utf-8')
