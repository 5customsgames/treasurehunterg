from pathlib import Path
b=bytearray(Path('work/diagnostics/alpha25_extended_font_probe.sfc').read_bytes());assert b[0x10497:0x104a2]==bytes.fromhex('0101180010007000207e80');b[0x1049b]=0x20;Path('work/diagnostics/alpha25_extended_dma_probe.sfc').write_bytes(b)
