from pathlib import Path
p=Path('outputs/treasure_hunter_fr/thg_project.py');s=p.read_text(encoding='utf-8');anchor='            pointer=pc_to_cpu(descriptor_body)&0xffff';assert anchor in s;s=s.replace(anchor,"""            for operand in (thg_title.POINTER_LOW,thg_title.POINTER_HIGH):
                if any(p<=operand<p+n for p,n in protected_writes):
                    raise ValueError('Chevauchement du pointeur des sprites du titre.')
"""+anchor);p.write_text(s,encoding='utf-8')
p=Path('outputs/treasure_hunter_fr/thg_title.py');s=p.read_text(encoding='utf-8').replace('Écran titre : charger une partie','Écran titre : continuer la partie');p.write_text(s,encoding='utf-8')
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');anchor="if len(sys.argv)>4 and sys.argv[4]=='load_title':";assert anchor in s;s=s.replace(anchor,"""if len(sys.argv)>4 and sys.argv[4] in ('continue_title','new_title'):
 script=script.replace('emu.setInput(buttons,0)', 'if frame>=1800 then buttons.start=false;buttons.a=(frame>=1900 and frame<1904) or (frame>=2500 and frame<2504) end\\n emu.setInput(buttons,0)')
 if sys.argv[4]=='new_title':
  script=script.replace('emu.setInput(buttons,0)', 'buttons.up=frame>=1850 and frame<1854; if frame>=2500 then buttons.a=false end\\n emu.setInput(buttons,0)')
"""+anchor)
anchor="lua=out/'run.lua';lua.write_text(script)";assert anchor in s;s=s.replace(anchor,"""if len(sys.argv)>9 and sys.argv[9] in ('title_up','title_down'):
 direction='up' if sys.argv[9]=='title_up' else 'down'
 script=script.replace('emu.setInput(buttons,0)', f'if frame>=1850 and frame<1854 then buttons.{direction}=true end\\n emu.setInput(buttons,0)')
"""+anchor);p.write_text(s,encoding='utf-8')
