from pathlib import Path
from PIL import Image
im=Image.open(r'C:\Users\UniKennY\Documents\Codex\2026-12-01\on-x20\work\emulation\alpha20_title_user_up\frame02400.png');im.crop((80,98,176,120)).resize((768,176),Image.Resampling.NEAREST).save('work/credits_original_zoom.png')
