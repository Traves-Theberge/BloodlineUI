#!/usr/bin/env python3
"""Print a local Git package manifest pinned to this independent repository's HEAD."""
import argparse
from pathlib import Path
import re
import subprocess

parser = argparse.ArgumentParser()
parser.add_argument("name", nargs="?", default="sample")
a = parser.parse_args()
if not re.fullmatch(r"[A-Za-z_][A-Za-z_0-9]*", a.name):
    parser.error("choose a single Blood namespace identifier")
root = Path(__file__).resolve().parents[1]
revision = subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()
print(f'''Package {{
    name: "{a.name}"
    entry: "{a.name}.main"
    toolchain: "0.0.24"
    deps: [
        Dep {{ name: "ui", source: .Blood, allow_ffi: true, allow_callbacks: ["blood_ui_live_relayout_cb"] }}
        Dep {{ name: "ui.app", source: .Blood, allow_ffi: true }}
        Dep {{ name: "bloodkit", source: .Git {{ url: "{root.as_uri()}", rev: "{revision}", path: "packages/kit" }} }}
    ]
}}''')
