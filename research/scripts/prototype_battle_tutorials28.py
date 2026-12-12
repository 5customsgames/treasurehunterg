from pathlib import Path
import sys,struct,json,hashlib
sys.path.insert(0,'outputs/treasure_hunter_fr')
from thg_codec import Decoder,encode,french_font
from thg_project import jump,encoded_widths
source=Path('work/roms/en.sfc').read_bytes();r=bytearray(Path('work/treasure_hunter_fr_alpha27_candidate.sfc').read_bytes());d=Decoder(source);p=0x3e0000;changes=[]
for start,text in [(0x2fb67,"À toi de jouer ! Tu peux agir\ntant qu'il te reste assez d'ACT !"),(0x2fbc5,"Les plus rapides agissent\nen premier !")]:
 original=d.decode(start);raw=encode(text);widths=encoded_widths(raw,source,french_font(source));assert len(widths)<=2 and max(widths)<=216,widths
 end=start+original['length']-1;body=raw+jump(end);assert r[p:p+len(body)]==b'\xff'*len(body)
 r[p:p+len(body)]=body;r[start:end]=jump(p)+b'\x11'*(end-start-5);changes.append(dict(source=start,body=p,original=original['text'],french=text,widths=widths,end=end));p+=((len(body)+15)//16)*16
r[0x7fdc:0x7fe0]=bytes.fromhex('ffff0000');checksum=sum(r)&65535;struct.pack_into('<HH',r,0x7fdc,checksum^65535,checksum)
Path('work/diagnostics/alpha28_tutorial_probe_2lines.sfc').write_bytes(r);Path('work/tutorial_reader_probe28_2lines.json').write_text(json.dumps(dict(sha256=hashlib.sha256(r).hexdigest(),changes=changes,limits=['Diagnostic hardcoded free-space allocation; integrate compiler allocator before delivery','Three-line earlier prototype clipped: battle tutorial window has only two visible lines']),ensure_ascii=False,indent=2),encoding='utf-8');print('Built two-line tutorial probe')
