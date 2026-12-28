#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify2act/hard_session.py
==========================
Runs the harder tasks H1-H4 on fixed start layouts, one method at a time. Read HARD_TASKS.md first.

    python3 verify2act/hard_session.py --method ours --task h3 --layouts 1-5

This file only adds to the pipeline: it registers the new goals and calls v2a_session.py once per layout (one episode
each), with the settings of the earlier real runs (1 timestep, unverified plans are executed). It also
  - prints the block positions of the layout before each episode,
  - stops before any block is moved if the plan server runs another method or other settings than asked for,
  - saves the server's full reply next to the episode (plan_reply_*.json), which the analysis needs,
  - skips layouts that already have a labelled episode of this method (--redo runs them again).
Results: verify2act/results/hard_<layout>_<method>_<time>/
"""
import argparse
import glob
import json
import shutil
import os
import subprocess
import sys
import time
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

HARD_TASKS = {
    "h1": "Put the red block to the left of the blue block",
    "h2": "Put the green block to the right of the yellow block",
    "h3": "Stack the blue block on top of the yellow block",
    "h4": "Put the blue block and the yellow block into the bin",
}
METHODS = {"ours": "v2a_wm", "rla": "rla_wm", "vlm": "vlm_only", "twin": "twin_sim"}
LAYOUTS = Path(__file__).resolve().parent / "hard_layouts"


def check_setup(reply, method):
    """Why this server reply must not be used for ``method`` ('' when it is fine)."""
    if reply.get("wm_mode") != METHODS[method]:
        return "the plan server runs %s, not %s" % (reply.get("wm_mode"), METHODS[method])
    setup = reply.get("setup") or {}
    if "dofbot_neutral" not in str(setup.get("prompt_config")):
        return "the plan server does not use the neutral prompt; start it with ral_revision/runs/robot_hard_server.sh"
    if method != "vlm" and not setup.get("real2sim_stacks"):
        return "the plan server runs without --real2sim-stacks; start it with ral_revision/runs/robot_hard_server.sh"
    return ""


def run_one(method, task, layout, name, results_root, jetson_ip, dry_run):
    """Child process: one episode through v2a_session.main()."""
    from verify2act import v2a_pipeline, v2a_session
    from verify2act.remote.planner_client import PlanServerClient

    v2a_pipeline.TASK_PRESETS.update(HARD_TASKS)
    out = Path(results_root) / name
    out.mkdir(parents=True, exist_ok=True)
    inner = PlanServerClient.plan

    def plan(self, *a, **k):
        r = inner(self, *a, **k)
        n = len(list(out.glob("plan_reply_*.json")))
        (out / ("plan_reply_%d.json" % n)).write_text(json.dumps(r, indent=1))
        why = check_setup(r, method)
        if why:
            print("\n*** WRONG SERVER: %s. No block was moved. ***\n" % why, flush=True)
            raise RuntimeError("wrong server setup: " + why)
        return r

    PlanServerClient.plan = plan
    (out / "hard.json").write_text(json.dumps({"method": method, "task": task, "layout": layout, "dry_run": dry_run}))

    ap = argparse.ArgumentParser()
    v2a_pipeline.add_loop_args(ap)
    flags = ap._option_string_actions
    argv = ["--task", task, "--episodes", "1", "--jetson_ip", jetson_ip, "--session_name", name, "--results_root", results_root]
    for f in (["--plan_server"], ["--max_steps", "1"], ["--execute_unverified"]):
        if f[0] in flags:
            argv += f
        elif f[0] != "--execute_unverified":
            raise SystemExit("v2a_session.py on this machine has no %s flag" % f[0])
        else:
            print("note: this version has no --execute_unverified flag; using its default")
    if dry_run:
        argv.append("--dry_run")
    sys.argv = ["v2a_session.py"] + argv
    v2a_session.main()


def collect_episode(results_root, name):
    """Newer v2a_session.py versions write to <results_root>/<wm_mode>/<name>/: copy the episode record next to the plan replies."""
    d = os.path.join(results_root, name)
    if not os.path.exists(os.path.join(d, "episodes.jsonl")):
        for f in glob.glob(os.path.join(results_root, "*", name, "episodes.jsonl")):
            shutil.copy(f, d)


def episode_status(d):
    """(state, episode record): done | infra | none"""
    try:
        rec = json.loads(open(os.path.join(d, "episodes.jsonl")).readlines()[-1])
    except (OSError, IndexError, ValueError):
        return "none", None
    if rec.get("aborted") or any("server error" in r for r in rec.get("reject_reasons", [])):
        return "infra", rec
    replies = sorted(glob.glob(os.path.join(d, "plan_reply_*.json")))
    if replies and rec.get("real_success") is None:
        reply = json.load(open(replies[-1]))
        if reply.get("done") and not reply.get("plan"):      # "already done": wrong, these start scenes never meet the goal
            rec["real_success"] = False
    return ("done" if rec.get("real_success") is not None else "none"), rec


def parse_layouts(text):
    ks = []
    for part in text.split(","):
        a, _, b = part.partition("-")
        ks += list(range(int(a), int(b or a) + 1))
    return ks


def main():
    ap = argparse.ArgumentParser(description="Harder tasks H1-H4 on fixed layouts")
    ap.add_argument("--method", choices=sorted(METHODS), required=True, help="must match the running plan server")
    ap.add_argument("--task", choices=sorted(HARD_TASKS), required=True)
    ap.add_argument("--layouts", default="1-10", help="e.g. 1-5 or 3,7 (11 and 12 are spares)")
    ap.add_argument("--jetson_ip", default="127.0.0.1")
    ap.add_argument("--dry_run", action="store_true", help="plan only; the arm never moves, nothing counts as done")
    ap.add_argument("--redo", action="store_true", help="also run layouts that already have a labelled episode")
    ap.add_argument("--results_root", default=str(_ROOT / "verify2act" / "results"))
    ap.add_argument("--child", nargs=2, metavar=("LAYOUT", "NAME"), help=argparse.SUPPRESS)
    a = ap.parse_args()
    if a.child:
        return run_one(a.method, a.task, a.child[0], a.child[1], a.results_root, a.jetson_ip, a.dry_run)

    sheets = {l["id"]: l for l in json.loads((LAYOUTS / a.task.upper() / "layouts.json").read_text())}
    summary = []
    for k in parse_layouts(a.layouts):
        lid = "%s-L%d" % (a.task.upper(), k)
        lay = sheets[lid]
        old = [d for d in glob.glob(os.path.join(a.results_root, "hard_%s_%s_*" % (lid, a.method))) if episode_status(d)[0] == "done"]
        if old and not (a.redo or a.dry_run):
            print("%s: already done for %s (%s)" % (lid, a.method, os.path.basename(old[0])))
            continue
        print("\n" + "=" * 90)
        print("%s   method: %s   goal: %s" % (lid, a.method, lay["goal"]))
        print("sheet: %s" % (LAYOUTS / a.task.upper() / (lid + ".png")))
        for row in lay["placement"]:
            print("   " + row)
        print("=" * 90, flush=True)
        name = "hard_%s_%s_%s%s" % (lid, a.method, "dry_" if a.dry_run else "", time.strftime("%Y%m%d_%H%M%S"))
        # A new process per layout: roslibpy cannot reconnect inside one process.
        cmd = [sys.executable, os.path.abspath(__file__), "--method", a.method, "--task", a.task, "--jetson_ip", a.jetson_ip,
               "--results_root", a.results_root, "--child", lid, name] + (["--dry_run"] if a.dry_run else [])
        code = subprocess.call(cmd, cwd=str(_ROOT))
        collect_episode(a.results_root, name)
        state, rec = episode_status(os.path.join(a.results_root, name))
        if a.dry_run:
            replies = sorted(glob.glob(os.path.join(a.results_root, name, "plan_reply_*.json")))
            state = "dry run, plan: %s" % (json.load(open(replies[-1]))["plan"] if replies else None)
        elif state == "done":
            state = "SUCCESS" if rec["real_success"] else "failure"
        elif state == "infra":
            state = "NOT COUNTED (server error): run this layout again"
        else:
            state = "NOT COUNTED (no label, exit code %s): run this layout again" % code
        summary.append((lid, state))
        print("\n>>> %s %s: %s" % (lid, a.method, state))
        if state.startswith("NOT") and input("Press Enter for the next layout, q to stop ... ").strip().lower() == "q":
            break
    print("\n=== %s, %s ===" % (a.task, a.method))
    for lid, state in summary:
        print("%-8s %s" % (lid, state))


if __name__ == "__main__":
    main()
