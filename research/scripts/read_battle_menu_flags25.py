from pathlib import Path
w=Path('work/emulation/alpha25_natural_battle_menu/snesWorkRam.bin').read_bytes();print('1800',w[0x1800:0x1804].hex(),'18c0',w[0x18c0:0x18c4].hex())
