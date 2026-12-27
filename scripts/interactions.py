#!/usr/bin/env python3
"""Drive native UI input events and assert actual state transitions."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parents[1]
live = "root/body/content/live"
sidebar = "root/sidebar/groups"
tree = f"{live}/workspace/index/tree"
draft = f"{live}/forms/quick/name/input"
flow = f"{live}/workflow-stage/professional-flow"
cases = [
    ("sidebar-reveal", "pattern:form-quick", "--click", f"{sidebar}/forms/header/toggle",
     ("--then", f"{sidebar}/forms/header/open"), r"scene=pattern:form-quick group=1 expanded=true"),
    ("queue-conflict", "pattern:flow-active-queue", "--click", f"{flow}/job-1/entry/handle",
     ("--width", "380", "--then", f"{flow}/transport"), r"flag4=true flag8=true"),
    ("batch-conflict", "pattern:flow-batch-status", "--click", f"{flow}/job-0/entry/handle",
     ("--dark", "--then", f"{flow}/transport"), r"flag4=true flag8=true"),
    ("sidebar-navigate", "pattern:form-quick", "--click", f"{sidebar}/data/header/toggle",
     ("--then", f"{sidebar}/data/items/pattern:data-record-readable"), r"scene=pattern:data-record-readable group=2 expanded=true"),
    ("sidebar-fold", "pattern:form-quick", "--activate", draft,
     ("--input", "Studio", "--then", f"{sidebar}/forms/header/toggle"), r"text=Studio .*scene=pattern:form-quick group=1 expanded=false"),
    ("sidebar-reselect", "pattern:form-quick", "--activate", draft,
     ("--input", "Studio", "--then", f"{sidebar}/forms/items/pattern:form-quick"), r"text=Studio .*scene=pattern:form-quick"),
    ("appearance", "pattern:form-quick", "--activate", draft,
     ("--input", "Studio", "--then", "root/sidebar/footer/appearance"), r"text=Studio .*dark=true"),
    ("tree-fold", "pattern:nav-tree", "--click", f"{tree}/notes/select",
     ("--then", f"{tree}/work/disclosure"), r"choice=2 .*flag1=true"),
    ("batch-select", "pattern:nav-selection-bar", "--click", f"{live}/a",
     ("--then", f"{live}/selection/commands/all"), r"flag0=true flag1=true"),
    ("chart-point", "pattern:data-history-trend", "--click", f"{live}/history/plot", ("--dark",), r"choice=2"),
    ("chart-row", "pattern:data-history-trend", "--click", f"{live}/history/#3", ("--width", "640"), r"choice=3"),
    ("sort-selection", "pattern:data-record-columns", "--click", f"{live}/records/#8",
     ("--then", f"{live}/order/sort"), r"choice=8 .*flag0=true"),
    ("filter-selection", "pattern:data-record-columns", "--click", f"{live}/records/#12",
     ("--then", f"{live}/order/recent"), r"choice=12 .*flag1=true"),
    ("no-results", "pattern:data-asset-matches", "--activate", f"{live}/search/query", ("--input", "zzz"), r"text=zzz"),
    ("clear-filter", "pattern:feedback-no-results", "--click", f"{live}/feedback/filtered/query/clear", (), r"flag0=true"),
    ("retry", "pattern:feedback-refresh", "--click", f"{live}/feedback/recovery/failure/retry", ("--dark",), r"choice=1"),
    ("stop-waiting", "pattern:feedback-await", "--click", f"{live}/feedback/wait/stop", ("--width", "380"), r"choice=2"),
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
parser = argparse.ArgumentParser()
parser.add_argument("--output", type=Path, default=root / "artifacts/interactions")
out = parser.parse_args().output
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
