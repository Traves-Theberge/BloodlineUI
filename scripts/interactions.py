#!/usr/bin/env python3
"""Drive native UI input events and assert actual state transitions."""
import hashlib
import json
import re
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parents[1]
live = "root/body/content/live"
cases = [
    ("navigate", "pattern:nav-rail", "--click", f"{live}/workspace/rail/recent", (), r"choice=1"),
    ("stepper", "pattern:form-stepper", "--activate", f"{live}/forms/quantity/stepper/increase", (), r"choice=1"),
    ("text", "pattern:form-quick", "--activate", f"{live}/forms/quick/name/input", ("--input", "Studio Demo"), r"text=Studio Demo"),
    ("choice", "pattern:form-rich-choice", "--activate", f"{live}/forms/choices/any/choose", (), r"choice=1"),
    ("record", "pattern:data-record-columns", "--click", f"{live}/records/#1", (), r"choice=1"),
    ("count", "pattern:feedback-counter", "--activate", f"{live}/feedback/step", (), r"choice=1"),
    ("undo", "pattern:feedback-reversal", "--activate", f"{live}/feedback/archive/actions/undo", (), r"choice=1"),
    ("gate-refuses-empty", "pattern:feedback-phrase-gate", "--click", f"{live}/feedback/gate/actions/confirm", (), r"choice=0"),
    ("gate-accepts-exact", "pattern:feedback-phrase-gate", "--activate", f"{live}/feedback/gate/phrase", ("--input", "RESET", "--then", f"{live}/feedback/gate/actions/confirm"), r"choice=2.*text=RESET"),
    ("review-refuses-no-decision", "pattern:flow-task-review", "--activate", f"{live}/workflow-stage/professional-flow/confirm", (), r"secondary=0 last= text="),
    ("review-approve-draft", "pattern:flow-task-review", "--activate", f"{live}/workflow-stage/professional-flow/options/option-2", ("--then", f"{live}/workflow-stage/professional-flow/confirm"), r"secondary=3 last=Local draft"),
    ("queue-cancel-retry", "pattern:flow-active-queue", "--activate", f"{live}/workflow-stage/professional-flow/job-0/entry/handle", ("--then", f"{live}/workflow-stage/professional-flow/job-0/entry/handle"), r"flag0=false"),
    ("queue-cancel", "pattern:flow-active-queue", "--activate", f"{live}/workflow-stage/professional-flow/job-0/entry/handle", (), r"flag0=true"),
    ("media-frame-inspect", "pattern:flow-cutline", "--activate", f"{live}/workflow-stage/professional-flow/transport", (), r"running=true"),
    ("media-seek", "pattern:flow-cutline", "--activate", f"{live}/workflow-stage/professional-flow/seek/position-controls/next", (), r"progress=0\.1"),
    ("empty-import-refused", "pattern:flow-import-verify", "--activate", f"{live}/workflow-stage/professional-flow/total/confirm", (), r"choice=0.*last= text="),
    ("import-selected", "pattern:flow-import-verify", "--activate", f"{live}/workflow-stage/professional-flow/selection/mark-0/mark", ("--then", f"{live}/workflow-stage/professional-flow/total/confirm"), r"last=Import selected: 1 files.*flag0=true"),
]
out = root / "artifacts/interactions"
out.mkdir(parents=True, exist_ok=True)
results=[]
for name, scene, method, target, extra, expected in cases:
 f=out / f"{name}.png"
 cp=subprocess.run([str(root/"build/bloodlineui-studio"),"--scene",scene,method,target,*extra,"--snap",str(f)],capture_output=True,text=True,timeout=25)
 ok=cp.returncode==0 and bool(re.search(expected,cp.stdout)) and f.is_file()
 r={"name":name,"scene":scene,"ok":ok,"expected":expected,"output":cp.stdout.strip(),"stderr":cp.stderr.strip()}
 if ok: r["sha256"]=hashlib.sha256(f.read_bytes()).hexdigest()
 print(name, "passed" if ok else "failed", cp.stdout.strip(), cp.stderr.strip(), flush=True)
 results.append(r)
(out/"report.json").write_text(json.dumps(results,indent=2)+"\n")
print(sum(r["ok"] for r in results),"/",len(results),"native interaction probes")
if not all(r["ok"] for r in results): raise SystemExit(1)
