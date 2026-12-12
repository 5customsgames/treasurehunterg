from pathlib import Path
for f in Path('work/emulation/alpha20_title_tiles').glob('decoded_*.bin'):
 v=f.read_bytes();print(f.name,len(v),v[:24].hex())
