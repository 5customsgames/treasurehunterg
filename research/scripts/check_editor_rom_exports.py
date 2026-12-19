"""Regression checks for the US/JP ROM selection and editor export actions.

Run from the repository root with exact personal source ROMs in work/roms/en.sfc
and work/roms/jp.sfc, plus the current French build at work/build38/fr.sfc.
No source ROM is written into the repository or release archive.
"""
import json
import sys
import tempfile
import zipfile
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path("outputs/treasure_hunter_fr").resolve()))
import thg_editor as editor_module
from thg_bases import identify_path
from thg_codec import load_rom
from thg_editor import Editor, rom_payload_with_header
from thg_project import apply_ips, make_ips

US = Path("work/roms/en.sfc")
JP = Path("work/roms/jp.sfc")
TARGET = Path("work/build38/fr.sfc")
assert identify_path(US)["key"] == "us", "Exact US base not recognized"
assert identify_path(JP)["key"] == "jp", "Exact JP base not recognized"
us = US.read_bytes()
jp = JP.read_bytes()
target = TARGET.read_bytes()
assert apply_ips(us, make_ips(us, target)) == target, "US IPS round-trip failed"
assert apply_ips(jp, make_ips(jp, target)) == target, "JP IPS round-trip failed"
print("PASS US and JP IPS rebuild the exact same French target")
assert rom_payload_with_header(US, target, False) == target
assert rom_payload_with_header(JP, target, True) == target
print("PASS raw SFC inputs produce headerless French ROM outputs")

header = bytes((i % 256 for i in range(512)))
class FakeVar:
    def __init__(self, value=""):
        self.value = value
    def get(self):
        return self.value

with tempfile.TemporaryDirectory() as td:
    td = Path(td)
    us_zip = td / "us_headered.zip"
    jp_zip = td / "jp_headered.zip"
    with zipfile.ZipFile(us_zip, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("source.sfc", header + us)
    with zipfile.ZipFile(jp_zip, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("source.sfc", header + jp)
    assert identify_path(us_zip)["key"] == "us"
    assert identify_path(jp_zip)["key"] == "jp"

    app = Editor.__new__(Editor)
    app.rom = us
    app.base = identify_path(us_zip)
    app.jp_base = identify_path(jp_zip)
    app.rom_path = FakeVar(str(us_zip))
    app.rom_path_jp = FakeVar(str(jp_zip))
    app.path = td / "project_fr.json"
    app.project = {"test": True}
    app.save = lambda: True
    outputs = {
        "us_ips": td / "us.ips",
        "us_rom": td / "us_fr.sfc",
        "jp_ips": td / "jp.ips",
        "jp_rom": td / "jp_fr.sfc",
    }
    active_kind = [None]
    def choose_output(**kwargs):
        return str(outputs[active_kind[0]])
    for kind in ("us_ips", "us_rom", "jp_ips", "jp_rom"):
        active_kind[0] = kind
        with patch.object(editor_module.filedialog, "asksaveasfilename", side_effect=choose_output), \\
             patch.object(editor_module.messagebox, "showinfo"), \\
             patch.object(editor_module.messagebox, "showerror") as showerror:
            with patch.object(editor_module, "build_project", return_value=(target, {})):
                app.export_as(kind)
            assert not showerror.called, f"Editor reported an error for {kind}"

    assert apply_ips(us, outputs["us_ips"].read_bytes()) == target
    assert apply_ips(jp, outputs["jp_ips"].read_bytes()) == target
    assert outputs["us_rom"].read_bytes() == header + target
    assert outputs["jp_rom"].read_bytes() == header + target
    for kind in ("us_ips", "jp_ips"):
        report = json.loads(outputs[kind].with_suffix(".build.json").read_text(encoding="utf-8"))
        key = "us_export" if kind == "us_ips" else "japanese_export"
        assert report[key]["target_size"] == len(target)
        assert report[key]["ips_sha256"]
print("PASS all four editor exports work from ZIP sources and preserve copier headers")

class FakeButton:
    def __init__(self):
        self.state = None
    def configure(self, **kwargs):
        self.state = kwargs["state"]

app = Editor.__new__(Editor)
app.rom = None
app.base = None
app.jp_base = None
app.rom_path_jp = FakeVar("")
app.export_button = FakeButton()
app.export_us_rom_button = FakeButton()
app.export_jp_button = FakeButton()
app.export_jp_rom_button = FakeButton()
app.update_export_states()
assert [app.export_button.state, app.export_us_rom_button.state,
        app.export_jp_button.state, app.export_jp_rom_button.state] == ["disabled"] * 4
app.rom = us
app.base = {"key": "us"}
app.update_export_states()
assert [app.export_button.state, app.export_us_rom_button.state,
        app.export_jp_button.state, app.export_jp_rom_button.state] == ["normal", "normal", "disabled", "disabled"]
app.jp_base = {"key": "jp"}
app.rom_path_jp.value = str(JP)
app.update_export_states()
assert [app.export_button.state, app.export_us_rom_button.state,
        app.export_jp_button.state, app.export_jp_rom_button.state] == ["normal"] * 4
app.rom = None
app.update_export_states()
assert [app.export_button.state, app.export_us_rom_button.state,
        app.export_jp_button.state, app.export_jp_rom_button.state] == ["disabled"] * 4
print("PASS editor export buttons follow US/JP source readiness")
