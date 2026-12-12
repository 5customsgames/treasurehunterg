from pathlib import Path
import json,hashlib
r=Path('work/diagnostics/alpha19_save_header_fr.sfc')
e={'status':'diagnostic_native_display_verified_not_integrated','text':'Choisir case','source_resource_pc':'25EC28','original_compressed_bytes':1490,'modified_compressed_bytes':1458,'decompressed_bytes':7314,'bottom_rows':['1BD2','1C52'],'top_rows':['1B92','1C12'],'rom_sha256':hashlib.sha256(r.read_bytes()).hexdigest(),'screenshot':'work/emulation/alpha19_save_header_fr_fixed/frame30000.png','remaining':['Now Saving!','No Data','place label'],'scope':'Native save screen reached through normal route; diagnostic ROM only, editor and public package unchanged.'}
Path('work/save_header_native_evidence.json').write_text(json.dumps(e,ensure_ascii=False,indent=2),encoding='utf-8')
p=Path('work/SESSION_CHECKPOINT.txt');old=p.read_text(encoding='utf-8');p.write_text('SAVE HEADER DIAGNOSTIC VERIFIED: Choisir case legible, both glyph rows and both map copies required. Optimal 1458 <=1490. Evidence work/save_header_native_evidence.json. NOT INTEGRATED/PACKAGED. Remaining Now Saving!, No Data, place labels.\n\n'+old,encoding='utf-8')
