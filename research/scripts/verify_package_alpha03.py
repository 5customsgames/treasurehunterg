import json,hashlib,zipfile
from pathlib import Path
r=Path('outputs/treasure_hunter_fr');sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert (r/'treasure_hunter_fr_alpha03.ips').read_bytes()==Path('work/package_alpha03_rebuilt.ips').read_bytes()
assert Path('work/treasure_hunter_fr_alpha03.sfc').read_bytes()==Path('work/package_alpha03_rebuilt.sfc').read_bytes()
folder=Path('work/package_check_alpha03');manifest=json.loads((folder/'manifest_files.json').read_text())
assert all(sha(folder/f)==h for f,h in manifest.items())
with zipfile.ZipFile(r/'Atelier_Treasure_Hunter_FR_alpha03.zip') as z:assert not any(f.lower().endswith(('.sfc','.smc')) for f in z.namelist())
report=dict(version='alpha03',checks=['Every manifest hash matches extracted package','Extracted toolkit reproduces published IPS byte-for-byte','Extracted toolkit reproduces tested ROM byte-for-byte','No ROM is distributed'],zip_sha256=sha(r/'Atelier_Treasure_Hunter_FR_alpha03.zip'),patch_sha256=sha(r/'treasure_hunter_fr_alpha03.ips'),built_rom_sha256=sha(Path('work/package_alpha03_rebuilt.sfc')))
(r/'verification_paquet_alpha03.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print('PASS package reproduction and hashes')
checkpoint=Path('work/SESSION_CHECKPOINT.txt');old=checkpoint.read_text(encoding='utf-8')
update='''CURRENT AUTHORITATIVE UPDATE: ALPHA03 PUBLISHED, 2026-12-01
The older notes below describe alpha02. Live outputs/treasure_hunter_fr now contains649 French draft fields:151events (24tutorials explicitly classified),403inventory,15battle names,80abilityfields. Complete game remains untranslated. Alpha03 ZIP and IPS published and byte-for-byte rebuilt from extractedpackage. Original alpha02 ZIP preserved.
Abilitytable:40slots at0172EA,4bytes/name+description bank9C, gameIDs8B..B2,34distinctpairs,6copies kept explicit. family abilities/categoryskills. UI names/descriptions, subject and subtype metadata tested. All599 assetfields independently verified. dialog_categories.json is a new required package dependency.
Corrected source handling:5-byte inline slots now short native relays (length3..5), originalFF preserved, padding safe0x11spaces, independent CF03/FDA0 event prepass checks. NearAllocator reserves all source spans including abilitylastFF0E7D44 and avoids firstFFafter nonFFdata. Far allocator likewise avoids terminators. Regression tests passed.
JP glyph mappings read directly from work/ability_kanji.png. Important:正面,貫通,十字,周囲,ACTmax; skills use PAmax, icecrossareas and lightningcasecount, not repeated hitcount. No battle stats modified.
Scripts:work/check_project.py (15 checks),work/check_editor.py (15checks),work/translate_abilities.py,work/package_alpha03.py. check_project writes verification_construction.json and diagnostic ROMs only underwork. Editor tests headlessTk, no Windowsautomation. All French statusdraft; fullgame/editorlayout validation stillpending.
Mesen current final build SHA371ede7946bb92bef6b68cc6fb814e9c4f62691890cfedbbf3856c7773bfb3d8. alpha03_final_opening16000frames exit0; inspected3100,3600,9000,15000,16000. alpha03_ability3600frames exit0; screenshot3100 displays Technique:Heurt with nativeF8168B. New screenshotapercu_technique_fr.png. Earlier alpha02 diagnostics retained and clearly scoped tooldbuild.
DocsLIRE_MOI,notes_techniques,etat_projet updated. verification_editeur andconstruction/emulation current; verification_paquet_alpha03 new. Old generic verification_paquet may still describealpha02; don't confuse them. Package excludes oldgenericreports and ROMs. Package manifest includes22files; verified against extractedcontents.
Next: continue entiregame translation/extraction, more battle names/dialogs; obtain populatedinventory/skillmenus forreal visual verification; places/menu graphics stillpending. Do not equate649fields withcompletegame. No further userapproval needed for authorized translation/toolwork.

OLDER CHECKPOINT FOR CONTEXT:
'''
checkpoint.write_text(update+old,encoding='utf-8')
