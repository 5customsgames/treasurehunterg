from pathlib import Path
from PIL import Image
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8').replace("('save_dump','caption_codec','name_codec')", "('save_dump','caption_codec','name_codec','menu_codec')").replace("('save_codec','caption_codec','name_codec')", "('save_codec','caption_codec','name_codec','menu_codec')")
s=s.replace("if len(sys.argv)>8 and sys.argv[8] in ('caption_codec','name_codec'):","if len(sys.argv)>8 and sys.argv[8] in ('caption_codec','name_codec','menu_codec'):")
old=" script=script.replace('emu.setInput(buttons,0)', ('if frame>=2000 then buttons.start=false;buttons.a=false end\\n emu.setInput(buttons,0)' if sys.argv[8]=='name_codec' else 'if frame>=1800 then buttons.start=false;buttons.a=false end\\n emu.setInput(buttons,0)'))";assert old in s;s=s.replace(old," if sys.argv[8]!='menu_codec':\n "+old)
p.write_text(s,encoding='utf-8')
im=Image.open('work/emulation/alpha21_menu_normal20/frame25200.png');im.crop((20,45,63,113)).resize((258,408)).save('work/main_menu_labels_en_crop21.png')
