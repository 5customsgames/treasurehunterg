from pathlib import Path
b=bytearray(Path('work/diagnostics/alpha25_all_inventory_fr_probe.sfc').read_bytes());assert b[0x10497:0x104a2]==bytes.fromhex('0101180010007000207e80');b[0x1049b]=0x20;Path('work/diagnostics/alpha25_battle_font_probe.sfc').write_bytes(b)
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');needle="if 'battle_menu_hold' in sys.argv:";block='''if 'inventory_both' in sys.argv:
 script=script.replace('emu.write(0x7e1cae+i-1,0,emu.memType.snesDebug)',"emu.write(0x7e1cae+i-1,0,emu.memType.snesDebug);emu.write(0x7e1c4a+i-1,item,emu.memType.snesDebug);emu.write(0x7e1cc2+i-1,0,emu.memType.snesDebug)")
 script=script.replace('emu.write(0x7e1c30,#items,emu.memType.snesDebug)',"emu.write(0x7e1c30,#items,emu.memType.snesDebug);emu.write(0x7e1c31,#items,emu.memType.snesDebug)")
if 'battle_items_hold' in sys.argv:
 gate=int(sys.argv[5])
 script=script.replace('emu.setInput(buttons,0)',f"if frame>={gate} then for key,_ in pairs(buttons) do buttons[key]=false end;buttons.x=frame<{gate+2};buttons.a=(frame>={gate+120} and frame<{gate+124}) or (frame>={gate+240} and frame<{gate+244}) end;emu.setInput(buttons,0)")
 script=script.replace('frame%100==0','frame%10==0')
''';assert needle in s;s=s.replace(needle,block+needle);p.write_text(s,encoding='utf-8')
