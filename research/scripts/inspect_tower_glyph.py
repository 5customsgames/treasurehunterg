import json
from pathlib import Path
v=json.loads(Path('work/place_labels_research_alpha19.json').read_text(encoding='utf-8'));print([x for x in v['entries'] if x['offset'] in [0x2472d7,0x2472d0]])
from PIL import Image
im=Image.open('work/save_location_jp_contact.png');im.crop((540,90,810,180)).resize((1080,360)).save('work/jp_save_location6.png')
