from pathlib import Path
p=Path('work/prepare_save_header_fr.py')
s=p.read_text();s=s.replace("for i,ch in enumerate(text):struct.pack_into('<H',raw,0x1c52+i*2,tile(ch))", "for base in (0x1bd2,0x1c52):\n for i,ch in enumerate(text):\n  word=tile(ch);struct.pack_into('<H',raw,base+i*2,word)\n  struct.pack_into('<H',raw,base-0x40+i*2,word-0x10 if ch!=' ' else word)")
p.write_text(s)
