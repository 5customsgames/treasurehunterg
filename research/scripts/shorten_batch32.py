from pathlib import Path
f=Path('work/translate_dialogues32.py');s=f.read_text(encoding='utf-8');pairs={"Mon âme pour l'amour du roi démon !":"Mon âme pour votre amour !",'Nous avons sans doute vu un souvenir du passé conservé par les fées.':'Un souvenir des fées nous est sans doute apparu.','Quoi ? Tu as quelque chose à redire !?':'Quoi ? Tu protestes !?','Surveille ton langage ! Nous sommes les soldats du royaume ! Compris !?':'Surveille ton langage ! Nous sommes soldats du roi !'}
for a,b in pairs.items():s=s.replace(a,b)
f.write_text(s,encoding='utf-8')
