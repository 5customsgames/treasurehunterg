from pathlib import Path
root=Path('outputs/treasure_hunter_fr')
(root/'thg_lz.py').write_text(Path('work/thg_lz.py').read_text(encoding='utf-8'),encoding='utf-8')
