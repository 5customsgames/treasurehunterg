from pathlib import Path
rom=Path('work/diagnostics/alpha20_continue_proven.sfc');save=Path('work/mesen/Saves/alpha20_continue_proven.srm');assert not save.exists();rom.write_bytes(Path('work/treasure_hunter_fr_alpha20_candidate.sfc').read_bytes());save.write_bytes(Path('work/emulation/alpha20_confirm_yes_final_sram/sram_28700.bin').read_bytes())
