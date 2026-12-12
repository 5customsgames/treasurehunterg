from pathlib import Path
p=Path('work/prototype_main_ui_fr21.py');s=p.read_text(encoding='utf-8');s=s.replace("if len(f)<=fn and len(m)<=mn:","if len(f)<=2656 and len(m)<=1585:")
s=s.replace("out[0x2f89be:0x2f89be+fn]=f.ljust(fn,b'\\0');out[0x2f9bb2:0x2f9bb2+mn]=m.ljust(mn,b'\\0');", "out[0x2f89be:0x2f89be+len(f)]=f;out[0x2f9bb2:0x2f9bb2+len(m)]=m;")
p.write_text(s,encoding='utf-8')
