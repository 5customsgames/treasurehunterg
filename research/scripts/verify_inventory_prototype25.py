from pathlib import Path
import sys,json,hashlib,struct
sys.path.insert(0,str(Path('outputs/treasure_hunter_fr').resolve()));from thg_lz import decompress
r=Path('work/roms/en.sfc').read_bytes();j=Path('work/roms/jp.sfc').read_bytes();base=Path('work/treasure_hunter_fr_alpha24_candidate.sfc').read_bytes();rom=Path('work/diagnostics/alpha25_all_inventory_fr_probe.sfc').read_bytes();sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();meta=json.loads(Path('work/inventory_extended_font25.json').read_text(encoding='utf-8'));font=bytes.fromhex(meta.pop('font_hex'));checks=[]
def check(value,name):
 assert value,name
 checks.append(name)
original0,n0=decompress(r,0x2f8020);addr=0x2f0000+struct.unpack_from('<H',rom,0x2f8002)[0];actual,n=decompress(rom,addr)
check(addr==0x2f8020+n0 and actual==font and len(actual)==8192,'Extended font begins immediately after unchanged source0 compressed stream')
check(rom[0x2f8020:addr]==r[0x2f8020:addr] and rom[0x2f8000:0x2f8002]==r[0x2f8000:0x2f8002],'Original source0 compressed bytes and pointer remain exact')
check(addr+n<=0x2f941e and rom[0x2f941e:0x2f9bb2]==r[0x2f941e:0x2f9bb2],'Repacked stream does not enter the following resource')
check(rom[0x12b94:0x12c2c]==r[0x12b94:0x12c2c],'Shared original conversion routine remains intact')
check(rom[0x104a2:0x104ad]==bytes.fromhex('0101180020007000207e80'),'Upload descriptor sends8192 bytes from7E2000 toVRAME000')
check(rom[0x10473:0x10478]==bytes.fromhex('a902853f22'),'Private conversion call processes512 sixteen-byte tiles')
runs=[];expected=bytes(x|(~font[i+1]&255) if i%2==0 else x for i,x in enumerate(font))
for name,item,word in [('alpha25_all_inventory_fr_probe',2,'ÉQUIPER'),('alpha25_potion_fr_probe',82,'BOIRE'),('alpha25_boots_fr_probe',76,'ENFILER'),('alpha25_frog_fr_probe',120,'---')]:
 d=Path('work/emulation')/name;m=json.loads((d/'run_manifest.json').read_text());v=(d/'snesVideoRam.bin').read_bytes();w=(d/'snesWorkRam.bin').read_bytes()
 check(m['exit_code']==0 and m['completed_frames']=='25220' and m['rom_sha256']==hashlib.sha256(rom).hexdigest(),'Completed identified prototype '+name)
 check(v[0xe000:]==expected,'All8192 font bytes match native transformed VRAM '+name)
 rowtop=struct.unpack_from('<4H',v,0x8108);runs.append(dict(run=name,item=item,visible_verb=word,mode=w[0x18e7],flags=w[0x18e3],manifest=m,screenshot_sha256=sha(d/'frame25200.png')))
# The fourteen commands are thirteen translated labels plus the untranslated disabled marker.
source_offsets=list(range(0x16a95,0x16abd,4));japanese=['そうび','はずす','はく','ぬぐ','きる','のむ','つかう','たべる','はなつ','あける'];words=meta['words'];labels=[dict(source_pc=off,source_hex=r[off:off+4].hex(),japanese=jp,jp_hex=j[off:off+4].hex(),french=word,columns=cols) for off,jp,word,cols in zip(source_offsets,japanese,words,meta['columns'])]
ptrs=json.loads(Path('work/inventory_pointer_probe25.json').read_text());ptrmap={int(k):v for k,v in ptrs['new_pointers'].items()}
for off in range(0x16a63,0x16a95,2):
 old=0x10000+(struct.unpack_from('<H',r,off)[0]&32767);new=struct.unpack_from('<H',rom,off)[0]
 check(new==ptrmap.get(old,struct.unpack_from('<H',r,off)[0]),'Only matching verb pointer groups retargeted '+hex(off))
check(rom[0x16abd:0x16ac1]==r[0x16abd:0x16ac1] and rom[0x16ac4]==255,'Disabled marker and discard terminator remain intact')
report=dict(date_client='2026-12-12',status='Diagnostic prototype only; published alpha24 unchanged',checks=checks,prototype_sha256=hashlib.sha256(rom).hexdigest(),font=dict(resource_pc=addr,bytes=8192,compressed=n,capacity=0x2f941e-addr,columns=meta['columns']),japanese_label_chart='work/inventory_jp_labels25.png; rendered from native originalJP VRAM',labels=labels,other_labels=[dict(japanese='わたす',french='DONNER'),dict(japanese='なげる',french='LANCER'),dict(japanese='すてる',french='JETER')],native_runs=runs,limitations=['Editor/build integration not yet implemented for inventory verbs.','Prototype hardcodes verified free ROM addresses; production must use shared allocators.','Upper VRAM page F000 ownership across other menus and battle paths still needs wider validation.','Only dagger/potion/boots verbs observed enabled here; frog command is disabled outside battle.','No complete playthrough or exhaustive text extraction certification.'])
Path('work/inventory_actions_audit25.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('PASS',len(checks),'targeted prototype checks; release24 unchanged')
