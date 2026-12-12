from pathlib import Path
p=Path('work/check_graphics.py');s=p.read_text(encoding='utf-8').replace('treasure_hunter_fr_alpha19_candidate.sfc','treasure_hunter_fr_alpha20_candidate.sfc').replace('n==1466','n==1469').replace('Four French labels','Seven French graphic fields').replace('four paired text rows','seven graphic fields')
a=s.index('for ident,bottom,width,blank,english,_,_ in g.FIELDS:');b=s.index("check(all(x==y",a)
s=s[:a]+'''for field in g.FIELDS:
 ident=field[0];blank=field[3];lines=selected[ident].split('\\n')
 for line_index,(bottom,width) in enumerate(g.positions(field)):
  line=lines[line_index] if line_index<len(lines) else ''
  for i,ch in enumerate(line.ljust(width)):
   word=g.glyph(ch,blank)
   for pos,expected in [(bottom+i*2,word),(bottom-64+i*2,word if ch==' ' else word-16)]:
    assert struct.unpack_from('<H',b,pos)[0]==expected
    allowed.update((pos,pos+1))
'''+s[b:]
anchor='for invalid in [b\'\'';pos=s.index(anchor)
s=s[:pos]+'''check(g.validate_text('G004.message','Confir-\\nmer ?')[1]==[56,40],'The two confirmation rows retain independent7/5 character limits')
reject(lambda:g.validate_text('G004.message','Confir-\\nmer ?!'),'Confirmation second-row overflow is rejected')
reject(lambda:g.validate_text('G004.message','A\\nB\\nC'),'A third confirmation row is rejected')
check(g.validate_text('G006.message','Non')[1]==[24],'Three-character Non uses the verified empty tile before the border')
original_vram=Path('work/emulation/alpha19_small_font_native_dump/snesVideoRam.bin').read_bytes()
for ch in "0123456789?!'.,&-:":
 tile=g.glyph(ch,0x2200)&1023
 assert any(original_vram[(tile-16)*32:tile*32]) or any(original_vram[tile*32:(tile+1)*32]),ch
check(True,'All newly exposed large-font symbols have existing native bitmap pixels')
'''+s[pos:]
s=s.replace("'compressed_bytes':1466", "'compressed_bytes':1469").replace('Native save and load titles, saving status and empty-slot label viewed. Other menu graphic paths remain uncovered.','Native save and load labels plus both confirmation selections viewed. SRAM tests are recorded separately. Other menu graphic paths remain uncovered.')
p.write_text(s,encoding='utf-8')
p=Path('work/check_editor.py');s=p.read_text(encoding='utf-8').replace("('menus',37)","('menus',40)").replace("==37,'Menus", "==40,'Menus")
anchor="app.tree.selection_set('M031.message');app.select();app.check()";assert anchor in s;s=s.replace(anchor,"""app.tree.selection_set('G004.message');app.select();app.check()
check(app.fr.get('1.0','end-1c')=='Confir-\\nmer ?' and '56, 40 px' in app.validation.get(),'Graphic confirmation is one editable message with two independently positioned rows')
"""+anchor);p.write_text(s,encoding='utf-8')
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8').replace("or k=='snesSpriteRam' then", "or k=='snesSpriteRam' or k=='snesCgRam' then").replace("(k=='snesSpriteRam' and 543 or 65535)", "(k=='snesSpriteRam' and 543 or (k=='snesCgRam' and 511 or 65535))");p.write_text(s,encoding='utf-8')
