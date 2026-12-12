from pathlib import Path
p=Path('work/run_mesen.py');s=p.read_text(encoding='utf-8');needle="if 'config_toggle' in sys.argv:";block='''if 'custom_rebind' in sys.argv:
 script=script.replace("if menu_sent_at then local t=frame-menu_sent_at; buttons.down=(t>=60 and t<64) or (t>=90 and t<94) end", "if menu_sent_at then local t=frame-menu_sent_at; buttons.down=(t>=60 and t<64) or (t>=90 and t<94) or (t>=240 and t<244) or (t>=300 and t<304) or (t>=760 and t<764) or (t>=820 and t<824) or (t>=880 and t<884) or (t>=940 and t<944); buttons.right=t>=360 and t<364; buttons.b=t>=600 and t<604; buttons.a=buttons.a or (t>=420 and t<424) or (t>=1000 and t<1004) end")
 script=script.replace('frame=frame+1',r"""frame=frame+1
 if frame==24550 or frame==24650 or frame==25100 then
  local f=assert(io.open(root..string.format('bindings_%d.json',frame),'w'))
  f:write(string.format('{"cursor":%d,"options":%d,"bindings":[',read(0x7e18a6),read(0x7e1d6a)))
  for i=0,3 do if i>0 then f:write(',') end;f:write(tostring(read(0x70079a+i*2)|(read(0x70079b+i*2)<<8))) end
  f:write(']}');f:close()
 end
""")
''';assert needle in s;s=s.replace(needle,block+needle);p.write_text(s,encoding='utf-8')
import shutil
for ver in [23,24]:shutil.copyfile(f'work/treasure_hunter_fr_alpha{ver}_candidate.sfc',f'work/diagnostics/alpha{ver}_custom_rebind_isolated.sfc')
