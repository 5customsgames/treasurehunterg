from pathlib import Path
import sys,json,hashlib,struct
sys.path.insert(0,'outputs/treasure_hunter_fr');from thg_lz import decompress
root=Path('work');rom=(root/'diagnostics/alpha26_inventory_switch_probe.sfc').read_bytes();base=(root/'treasure_hunter_fr_alpha24_candidate.sfc').read_bytes();meta=json.loads((root/'inventory_variant_all26.json').read_text(encoding='utf-8'));font=bytes.fromhex(meta.pop('font_hex'));usual,_=decompress(base,0x2f89be);checks=[]
def check(x,name):
 assert x,name
 checks.append(name)
check(len(font)==4096 and decompress(rom,0x3f8240)[0]==font,'Variant remains4096 bytes and is stored separately from standard font')
check(rom[0x2f8000:0x2f941e]==base[0x2f8000:0x2f941e],'Both original compressed font resources and pointer table remain byte-exact')
check(rom[0x10497:0x104ad]==base[0x10497:0x104ad],'World and battle transfer descriptors retain4096-byte lengths and native source addresses')
check(rom[0x12b94:0x12c2c]==base[0x12b94:0x12c2c],'Native conversion routine is unchanged')
check(rom[0x3f81fe:0x3f8210]==base[0x3f81fe:0x3f8210],'Original bankFF author/metadata bytes are not reused')
runs=[]
for name,source,converted in [('alpha26_switch_battle_frog_final',font,False),('alpha26_switch_world_potion_final',font,True),('alpha26_switch_to_custom_final',usual,True),('alpha26_switch_to_config_fixed',usual,True)]:
 d=root/'emulation'/name;manifest=json.loads((d/'run_manifest.json').read_text());v=(d/'snesVideoRam.bin').read_bytes()
 check(manifest['exit_code']==0 and manifest['completed_frames'] in ('53820','25220') and manifest['rom_sha256']==hashlib.sha256(rom).hexdigest(),'Completed current prototype '+name)
 expected=bytes(x|(~source[i+1]&255) if i%2==0 else x for i,x in enumerate(source)) if converted else source
 check(v[0xe000:0xf000]==expected,'Exact correct font page in native VRAM '+name)
 logs=[]
 if (d/'inventory_dp_trace.jsonl').exists():
  logs=[json.loads(line) for line in (d/'inventory_dp_trace.jsonl').read_text().splitlines()]
  check(bool(logs) and all(x['same_dp'] and x['same_registers'] and x['same_control_flags'] for x in logs),'DP3B..4C, X/Y/DBR/SP and control flags preserved '+name)
 runs.append(dict(name=name,manifest=manifest,register_observations=logs))
a=(root/'emulation/alpha26_switch_battle_frog_final/snesVideoRam.bin').read_bytes();b=(root/'emulation/alpha26_battle_frog_control24/snesVideoRam.bin').read_bytes()
for lo,hi in [(0,0x8000),(0xc000,0xe000),(0xf000,0x10000)]:check(a[lo:hi]==b[lo:hi],'Battle VRAM outside word/map page unchanged '+hex(lo)+'..'+hex(hi))
check((root/'emulation/alpha26_switch_to_custom_final/codec_calls.tsv').read_text().count('FF8240')==2,'Inventory variant loads once for one popup')
check('DF89BE' in (root/'emulation/alpha26_switch_to_custom_final/codec_calls.tsv').read_text().split('FF8240')[-1],'Standard font reloads before settings/customization')
report=dict(date_client='2026-12-12',status='Promising4096-byte context-switch prototype; not integrated or released',checks=checks,prototype_sha256=hashlib.sha256(rom).hexdigest(),words=meta['words'],columns=meta['columns'],native_runs=runs,limitations=['Hardcoded verified free addresses must become compiler allocations.','Font restore currently occurs on settings drawing, not every inventory-exit path.','Other menus, target-selection and use/give/throw/discard effects still need coverage.','Editor fields and production compilation not yet integrated.'])
(root/'inventory_context_switch26.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print('PASS',len(checks),'context-switch prototype checks')
