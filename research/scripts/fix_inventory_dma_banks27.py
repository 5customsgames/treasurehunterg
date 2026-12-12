from pathlib import Path
p=Path('outputs/treasure_hunter_fr/thg_inventory_commands.py');s=p.read_text(encoding='utf-8');start=s.index('def font_helper(');end=s.index('\n\ndef _converted',start)
s=s[:start]+'''def font_helper(raw_descriptor,converted_descriptor,raw_source,converted_source,original,back,conditional):
    descriptor_bank=raw_descriptor>>16
    if descriptor_bank!=converted_descriptor>>16 or descriptor_bank&0x40:
        raise ValueError('Les descripteurs DMA doivent être dans une banque à miroir WRAM bas.')
    if raw_source>>16!=converted_source>>16:raise ValueError('Sources de police réparties sur deux banques.')
    # Native B5C9 sets DBR to the descriptor bank and uses absolute low-RAM stores.
    # Descriptors in FF would silently write to ROM instead of the DMA queue.
    a=Assembler();a.emit('08 c230 48 da 5a 8b e230 a97e48ab')
    if conditional:
        a.emit('ad7f18 c90a');a.branch('f0','active');a.emit('c90c');a.branch('f0','active')
        a.emit('ae8818 e010');a.branch('90','loop');a.emit('a210');a.label('loop');a.emit('ca');a.branch('30','skip')
        a.emit('bd8918 c90a');a.branch('f0','active');a.emit('c90c');a.branch('f0','active');a.branch('80','loop')
        a.label('skip');a.branch('82','registers',True);a.label('active')
    for address in range(0x3B,0x4D):a.emit(f'a5{address:02x}48')
    a.emit('ad0018 8901');a.branch('f0','world')
    for descriptor,source,label in ((raw_descriptor,raw_source,'raw'),(converted_descriptor,converted_source,'world')):
        if label=='world':a.label('world')
        a.emit(f'a9{descriptor&255:02x}853b a9{descriptor>>8&255:02x}853c c220 a9'+(source&65535).to_bytes(2,'little').hex()+'853e e220')
        if label=='raw':a.branch('80','queue')
    a.label('queue');a.emit(f'a9{descriptor_bank:02x}853d a50e8541 a56b c23029ff00 c94000');a.branch('90','bounded');a.emit('a94000');a.label('bounded');a.emit('aa')
    # The native queue executes backwards. Coalesce our same-page ROM transfers,
    # so a later restore/load wins without two 4KiB jobs in one vertical blank.
    a.label('scan');a.emit('caca');a.branch('30','enqueue')
    for address,value in ((0x0460,0x7000),(0x0560,0x1000),(0x04A0,0x1801),(0x0520,0x8000|(raw_source>>16))):
        a.emit('bd'+address.to_bytes(2,'little').hex()+'c9'+value.to_bytes(2,'little').hex());a.branch('d0','scan')
    # Only the source offset changes; its 16-bit store is atomic against NMI.
    a.emit('a53e9de004 e230 a541c50e');a.branch('d0','enqueue');a.branch('82','queued',True)
    a.label('enqueue');a.emit('e23022c9b580');a.label('queued')
    for address in reversed(range(0x3B,0x4D)):a.emit(f'6885{address:02x}')
    a.label('registers');a.emit('c230 ab7afa6828');a.label('restored');a.code.extend(original)
    a.emit('5c'+back.to_bytes(3,'little').hex())
    return a.finish(),a.labels
''' + s[end:]
s=s.replace("descriptors.append(allocate(record,'font_dma_descriptor',near_font))", "descriptors.append(allocate(record,'font_dma_descriptor',near_stream))")
s=s.replace("font_helper(cpu(descriptors[choice]),cpu(descriptors[choice+1]),original,back,conditional)", "font_helper(cpu(descriptors[choice]),cpu(descriptors[choice+1]),cpu(data_addresses[choice]),cpu(data_addresses[choice+1]),original,back,conditional)")
p.write_text(s,encoding='utf-8')
