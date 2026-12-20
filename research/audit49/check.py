"""Focused editor and write tests. No general build or ROM output."""
import json,sys,tempfile,tkinter as tk
from pathlib import Path
o=Path('outputs/treasure_hunter_fr')
sys.path.insert(0,str(o))
import thg_editor as ui, thg_project as p, thg_audit49 as mod
rom=Path(sys.argv[1]).read_bytes()
font=p.french_font(rom)
rows=mod.sources(rom)
root=tk.Tk();root.withdraw()
edit=ui.Editor(root)
original=json.loads((o/'projet_fr.json').read_bytes())
assert len(edit.project['assets'])==len(original['assets'])+113
with tempfile.TemporaryDirectory() as tmp:
    edit.path=Path(tmp)/'copy.json'
    edit.rom=rom;edit.font=font
    for cat,n in zip(mod.LABELS,[26,13,74]):
        edit.category.set(mod.LABELS[cat]);edit.category_changed()
        ids=edit.tree.get_children()
        assert len(ids)==n,(cat,len(ids))
        edit.tree.selection_set(ids[0]);edit.select()
        assert str(edit.fr['state'])==('disabled' if n==74 else 'normal')
        if n!=74:
            edit.fr.insert('1.0',edit.rows[ids[0]]['english'])
            edit.check()
            print(edit.validation.get())
    assert edit.save()
    edit.open_project(edit.path)
    assert edit.project['entries']==original['entries']
    assert edit.project['assets'][:-113]==original['assets']
    assert sum(bool(x['french']) for x in edit.project['assets'][-113:])==2
root.destroy()
def reject(x,text):
    try:p.validate_asset(dict(x,french=text),rom,font)
    except ValueError:return
    raise AssertionError(text)
for x in rows:
    if x['active']:
        p.validate_asset(dict(x,french=x['english']),rom,font)
        reject(x,x['english'].replace('<F8:00>','').replace('<F8:1E>',''))
        reject(x,x['english']+'X'*100)
    else:reject(x,'TEST')
# Only artificial strings, no French project content in this fixture.
mini=dict(format=original['format'],source_sha256=original['source_sha256'],entries=p.candidates(rom),
          assets=[dict(x,french='') for x in original['assets']]+rows)
for x in mini['entries']:x['french']=''
for x in rows:
    if x['category']=='event_choices':x['french']=x['english']
    if x['category']=='battle_objectives':x['french']=x['english']+'!'
result,report=p.build_project(rom,mini)
assert report['translated']==39
for x in rows:
    if not x['active']:continue
    pc=x['offset'];end=pc+x['length']-1
    if x['category']=='event_choices':
        assert result[end:end+4]==rom[end:end+4] and result[pc:pc+2]==b'\xf8\x06'
        body=p.cpu_to_pc(int.from_bytes(result[pc+2:pc+5],'little'))
        raw=p.encode(x['french'])+p.jump(end)
        assert result[body:body+len(raw)]==raw
    else:
        for i in range(0x277d3,0x27893,5):
            if int.from_bytes(rom[i:i+2],'little')+0x18000==pc:
                body=int.from_bytes(result[i:i+2],'little')+0x18000
                raw=p.encode(x['french'])+b'\xff'
                assert result[body:body+len(raw)]==raw
print('OK 113 / 39',len(report['near_announcement_allocations']))
