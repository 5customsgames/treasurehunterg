from pathlib import Path
v=Path('work/emulation/alpha19_native_codec/decoded_ACB63E_7FA000.bin').read_bytes()
print(len(v),v[:48].hex());print(v.find(bytes.fromhex('602080207e207d20')))
