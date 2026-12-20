"""Assemble and smoke-test only the editable tool. Never include a ROM."""
from pathlib import Path
import tempfile,zipfile,sys,subprocess
o=Path('outputs/treasure_hunter_fr')
files=sorted(o.glob('thg_*.py'))+[o/name for name in (
 'Lancer_editeur.cmd','audit_sources49.json','audit_choices50.json','audit_windows51.json','battle_banner_font.json',
 'dialog_categories.json','dialog_source_roots.json','jp_characters.json','observed_short_roots.json','projet_fr.json')]
files.append(Path(__file__).with_name('RAPPORT51.md'))
with zipfile.ZipFile(sys.argv[1],'x',zipfile.ZIP_DEFLATED) as z:
    for f in files:z.write(f,'Atelier51/'+f.name)
with tempfile.TemporaryDirectory() as temp:
    with zipfile.ZipFile(sys.argv[1]) as z:
        assert not z.testzip()
        z.extractall(temp)
    subprocess.run([sys.executable,'-B','-c',"""
import tkinter as tk,thg_editor as ui
r=tk.Tk()
r.withdraw()
app=ui.Editor(r)
assert len(app.rows)==3860,len(app.rows)
for label,n in [('Consignes de combat',26),('Choix événementiels',15),('Événements à vérifier',39),('Fenêtres événementielles',35)]:
    app.category.set(label)
    app.category_changed()
    assert len(app.tree.get_children())==n
r.destroy()
print('OK 3860')
"""],cwd=Path(temp)/'Atelier51',check=True,timeout=45)
