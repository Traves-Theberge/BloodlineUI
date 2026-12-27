#!/usr/bin/env python3
"""Verify real native offscreen output for every registered pattern."""
import argparse
import hashlib
import json
from pathlib import Path
import struct
import subprocess
import time

root = Path(__file__).resolve().parents[1]
p = argparse.ArgumentParser()
p.add_argument("--binary", type=Path, default=root / "build/bloodlineui-studio")
p.add_argument("--output", type=Path, default=root / "artifacts/verification")
p.add_argument("--representative", action="store_true", help="one alternative of each scenario, both appearances")
a = p.parse_args()
out = a.output.resolve()
out.mkdir(parents=True, exist_ok=True)
catalog = json.loads((root / "docs/catalog.json").read_text())
binary = str(a.binary.resolve())
registry = subprocess.check_output([binary, "--list-scenes"], text=True).splitlines()
expected = [row["slug"] for row in catalog["patterns"]]
assert registry == expected, "native registry drift"
first = {}
for row in catalog["patterns"]:
    first.setdefault(row["family"], row["slug"])
selected = list(first.values()) if a.representative else registry
results = []
def render(scene, dark, width=1200, height=800, extra=(), name=None):
    key = name or (scene or "index").replace(":", "_")
    folder = out / ("dark" if dark else "light") / f"{width}x{height}"
    folder.mkdir(parents=True, exist_ok=True)
    f = folder / f"{key}.png"
    cmd = [binary, "--width", str(width), "--height", str(height), "--snap", str(f)]
    if scene:
        cmd += ["--scene", scene]
    if dark:
        cmd += ["--dark"]
    cmd += list(extra)
    tick = time.monotonic()
    cp = subprocess.run(cmd, text=True, capture_output=True, timeout=35)
    row = {"scene": scene, "dark": dark, "width": width, "height": height,
           "stdout": cp.stdout.strip(), "stderr": cp.stderr.strip(), "returncode": cp.returncode,
           "seconds": round(time.monotonic() - tick, 3), "file": str(f.relative_to(out))}
    try:
        data = f.read_bytes()
        w, h = struct.unpack(">II", data[16:24])
        assert data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR" and b"IEND" in data[-12:]
        assert w == width and h == height and len(data) > 1000
        assert "rendered nodes=" in row["stdout"] and cp.returncode == 0
        row.update(ok=True, sha256=hashlib.sha256(data).hexdigest(), bytes=len(data))
    except Exception as exc:
        row.update(ok=False, error=str(exc))
        print("FAIL", row, flush=True)
    results.append(row)
    (out / "report.json").write_text(json.dumps({"registry": len(registry), "families": catalog["families"], "renders": results}, indent=2))
    return row
for theme in (False, True):
    render("", theme)
    for idx, scene in enumerate(selected, 1):
        render(scene, theme)
        if idx % 20 == 0:
            print("dark" if theme else "light", idx, "/", len(selected), flush=True)
for scene in first.values():
    render(scene, False, 640, 800)
print("native PNGs", sum(r["ok"] for r in results), "/", len(results), flush=True)
if not all(r["ok"] for r in results):
    raise SystemExit(1)
