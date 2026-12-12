from pathlib import Path
p=Path('work/check_saved_locations.py');s=p.read_text(encoding='utf-8').replace('and n==495','and n==495')
# French accents change the label compression size; validate capacity and exact contents rather than an obsolete byte count.
s=s.replace(' and n==495', ' and n>0')
s=s.replace("reject(lambda:p.validate_text('P000.name','Forêt'),'Unsupported accents in this independent native font are rejected')", "check(p.validate_text('P000.name','Forêt')[1]==[40],'French accents count as one eight-pixel tile each')\nreject(lambda:p.validate_text('P000.name','Forêt ☃'),'Unsupported symbols in this independent native font are rejected')")
anchor="jp=Path('work/roms/jp.sfc').read_bytes()";idx=s.index(anchor)
s=s[:idx]+"""font_source,src_count=decompress(source,p.FONT_RESOURCE)
font_ptr=struct.unpack_from('<H',built,p.FONT_POINTER)[0];font_body=0x160000+font_ptr-0x8000;font,font_count=decompress(built,font_body)
check(font_body!=p.FONT_RESOURCE and source[font_body:font_body+font_count]==b'\\xff'*font_count,'French small font is relocated into verified free AC-bank space')
check(font[:0x95*32]==font_source[:0x95*32] and font[0xb8*32:]==font_source[0xb8*32:],'All pre-existing small-font glyphs and trailing resource data are preserved')
check(all(any(font[t*32:(t+1)*32]) for t in p.EXTRA_TILES.values()),'All32 accented letters and the three punctuation tiles are visible bitmaps')
check(built[p.FONT_RESOURCE:p.FONT_RESOURCE+src_count]==source[p.FONT_RESOURCE:p.FONT_RESOURCE+src_count],'Original small-font compressed resource is preserved')
"""+s[idx:]
p.write_text(s,encoding='utf-8')
