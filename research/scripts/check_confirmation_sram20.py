from pathlib import Path
import hashlib,json
results={}
for choice in ['no','yes']:
 d=Path('work/emulation/alpha20_confirm_'+choice+'_final_sram');a=(d/'sram_28100.bin').read_bytes();b=(d/'sram_28700.bin').read_bytes();changes=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y];results[choice]={'before':hashlib.sha256(a).hexdigest(),'after':hashlib.sha256(b).hexdigest(),'changed_bytes':len(changes),'first_changes':changes[:12],'last_change':max(changes) if changes else None,'saved_region_unchanged':a[2048:]==b[2048:],'other_slots_unchanged':a[4096:]==b[4096:]}
assert results['no']['before']==results['yes']['before'];assert results['no']['saved_region_unchanged'] and not results['yes']['saved_region_unchanged'] and results['yes']['other_slots_unchanged'];print(results);Path('work/confirmation_sram_evidence20.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
