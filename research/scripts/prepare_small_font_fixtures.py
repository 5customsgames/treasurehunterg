import sys,json,struct,hashlib
from pathlib import Path
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress,compress_optimal
source=Path('work/treasure_hunter_fr_alpha19_candidate.sfc').read_bytes();ptr=struct.unpack_from('<H',source,0x160012)[0];data,n=decompress(source,0x160000+ptr-0x8000);base=0x165000;cases={
 'small_accents_lower':'éèêëàâäî\nïôöùûüçœ','small_accents_upper':'ÉÈÊËÀÂÄÎ\nÏÔÖÙÛÜÇŒ','small_punctuation':'Pied O.\nGorgo-,'}
from thg_places import tile_word
reports=[]
for name,text in cases.items():
 raw=bytearray(data);chars=''.join(line.ljust(8) for line in text.split('\n'));struct.pack_into('<16H',raw,0,*[tile_word(ch) for ch in chars]);packed=compress_optimal(raw);r=bytearray(source);assert r[base:base+len(packed)]==b'\xff'*len(packed);r[base:base+len(packed)]=packed;struct.pack_into('<H',r,0x160012,0xd000);r[0x7fdc:0x7fe0]=b'\xff\xff\0\0';checksum=sum(r)&65535;struct.pack_into('<HH',r,0x7fdc,checksum^65535,checksum);path=Path('work/diagnostics/alpha19_'+name+'.sfc');path.write_bytes(r);reports.append({'name':name,'text':text,'rom_sha256':hashlib.sha256(r).hexdigest(),'fixture':'Only save location slot0 replaced with a font test; not an original location or a distributed ROM.'})
Path('work/small_font_fixture_manifest.json').write_text(json.dumps(reports,ensure_ascii=False,indent=2),encoding='utf-8')
p=Path('work/render_fr_save_locations.py');s=p.read_text(encoding='utf-8').replace('font,_=decompress(rom,0x162fd9)',"font_ptr=struct.unpack_from('<H',rom,0x160010)[0];font,_=decompress(rom,0x160000+font_ptr-0x8000)");p.write_text(s,encoding='utf-8')
