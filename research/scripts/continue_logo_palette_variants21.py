from pathlib import Path
p=Path('work/prepare_logo_probe21.py');s=p.read_text(encoding='utf-8').replace(' if colors==15:\n  assert len(packed)<=4796',' if len(packed)<=4796:').replace("Path('work/diagnostics/alpha21_logo_probe.sfc').write_bytes(r)","Path(f'work/diagnostics/alpha21_logo_probe_{colors}.sfc').write_bytes(r)");p.write_text(s,encoding='utf-8')
