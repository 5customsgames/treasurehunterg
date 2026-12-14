"""Smoke test the HUD category inside the real Tk editor (headless window).

Opens projet_fr.json, filters on « HUD / panneau de statut », checks that the
ten rows are listed, then validates ATTAQUE (28/32), SP (8/8) and FAIBLE
(21/24). No modal dialog and no save; writes nothing.
"""
import sys
import tkinter as tk

sys.path.insert(0, 'outputs/treasure_hunter_fr')
from thg_codec import load_rom, french_font
from thg_editor import Editor

root = tk.Tk()
root.withdraw()
editor = Editor(root)
editor.open_project('outputs/treasure_hunter_fr/projet_fr.json')
_, rom = load_rom('work/roms/en.sfc')
editor.rom = rom
editor.font = french_font(rom)

editor.category.set('HUD / panneau de statut')
editor.category_changed()
ids = [editor.tree.item(item, 'values')[0] for item in editor.tree.get_children()]
expected = [f'H{i:03d}.message' for i in range(10)]
assert ids == expected, (ids, expected)

editor.tree.selection_set('H003.message')
editor.select()
editor.check()
assert editor.validation.get().startswith('Panneau de statut : 28 px / maximum 32'), editor.validation.get()

editor.tree.selection_set('H002.message')
editor.select()
editor.check()
assert editor.validation.get().startswith('Panneau de statut : 8 px / maximum 8'), editor.validation.get()

editor.tree.selection_set('H009.message')
editor.select()
editor.check()
assert editor.validation.get().startswith('Panneau de statut : 21 px / maximum 24'), editor.validation.get()

print('PASS: editor lists 10 HUD rows; ATTAQUE 28/32; SP 8/8; FAIBLE 21/24')
root.destroy()
