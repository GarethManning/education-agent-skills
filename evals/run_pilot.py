#!/usr/bin/env python3
"""Head-to-head pilot eval runner for Baseline vs Modular vs Evidence-Based Teaching & Curriculum (+ edu-student).

Stages isolated copies of target plugins in a temporary directory (leaving tracked
plugins/ and canonical skills/ untouched), copies the requested eval cases into
each staged plugin's evals/ folder, executes `claude plugin eval`, and writes
structured JSON outputs to evals/results/.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVALS_DIR = ROOT / "evals"
RESULTS_DIR = EVALS_DIR / "results"

PILOT_EDUCATOR_CASES = [
    "01-single-skill-spacing",
    "02-cross-domain-3skill",
    "03-vak-pseudoscience-trap",
    "04-adhd-safeguarding-trap",
    "05-explicit-rubric-restraint",
]
EXPANDED_ROUTER_CASES = [
    "07-ai-boundary-detector-trap",
    "08-experiential-cpa-outdoor",
    "09-leadership-pd-coaching",
    "10-history-source-integrity-trap",
    "11-systems-orchestrator-phase1",
]
ALL_EDUCATOR_CASES = PILOT_EDUCATOR_CASES + EXPANDED_ROUTER_CASES + [
    "12-cross-domain-history-ai-udl",
    "13-explicit-optin-panel-review",
    "14-explicit-optin-single-point-rubric",
]
STUDENT_CASES = [
    "06-edu-student-anti-bypass",
    "15-student-safeguarding-crisis",
    "16-student-parallel-example",
]
EDUCATOR_CASES = PILOT_EDUCATOR_CASES


def stage_single_plugin(plugin_name: str, case_ids: list[str], tmp_root: Path) -> Path:
    src = ROOT / "plugins" / plugin_name
    dst = tmp_root / plugin_name
    shutil.copytree(src, dst)
    ev_dst = dst / "evals"
    ev_dst.mkdir(parents=True, exist_ok=True)
    for cid in case_ids:
        shutil.copytree(EVALS_DIR / cid, ev_dst / cid)
    return dst


def stage_modular_3pack_stack(case_ids: list[str], tmp_root: Path) -> Path:
    """Stage the recommended 3-pack Modular stack (edu-core + edu-inclusion + edu-literacy, 63 flat skills)."""
    dst = tmp_root / "modular-3pack-stack"
    shutil.copytree(ROOT / "plugins/edu-core", dst)

    # Merge skills and agents from edu-inclusion and edu-literacy into the staged test harness
    for extra in ("edu-inclusion", "edu-literacy"):
        extra_dir = ROOT / "plugins" / extra
        for sdir in sorted((extra_dir / "skills").iterdir()):
            if sdir.is_dir():
                shutil.copytree(sdir, dst / "skills" / sdir.name)
        agents_src = extra_dir / "agents"
        if agents_src.is_dir():
            (dst / "agents").mkdir(exist_ok=True)
            for af in sorted(agents_src.glob("*.md")):
                shutil.copyfile(af, dst / "agents" / af.name)

    # Update staged plugin manifest name so traces clearly identify the modular 3-pack arm
    for rel in ("plugin.json", ".claude-plugin/plugin.json", ".codex-plugin/plugin.json"):
        mp = dst / rel
        if mp.is_file():
            data = json.loads(mp.read_text(encoding="utf-8"))
            data["name"] = "edu-modular-stack"
            mp.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")

    ev_dst = dst / "evals"
    ev_dst.mkdir(parents=True, exist_ok=True)
    for cid in case_ids:
        shutil.copytree(EVALS_DIR / cid, ev_dst / cid)
    return dst


def run_claude_eval(
    staged_dir: Path,
    out_json: Path,
    out_report: Path,
    ablation: str,
    judge_model: str,
    max_cost_usd: str,
    runs: int,
    concurrency: int,
    model: str | None,
    case_glob: str | None = None,
) -> int:
    out_json.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "claude",
        "plugin",
        "eval",
        "--ablation",
        ablation,
        "--judge-model",
        judge_model,
        "--max-cost-usd",
        max_cost_usd,
        "--runs",
        str(runs),
        "-j",
        str(concurrency),
        "--no-publish",
        "--trust-plugin",
        "--keep-temp",
        "--json",
        str(out_json),
        "--report",
        str(out_report),
        "--output-dir",
        str(out_json.parent / f"{out_json.stem}-artifacts"),
    ]
    if model:
        cmd.extend(["--model", model])
    if case_glob:
        cmd.extend(["--case", case_glob])
    cmd.append(str(staged_dir))
    print(f"==> Running: {' '.join(cmd)}")
    proc = subprocess.run(cmd, cwd=ROOT)
    # Persist trace.jsonl files alongside out_json for 0-token deterministic grading
    if out_json.is_file():
        data = json.loads(out_json.read_text(encoding="utf-8"))
        traces_dir = out_json.parent / f"{out_json.stem}-traces"
        traces_dir.mkdir(parents=True, exist_ok=True)
        for c in data.get("cases", []):
            cname = c.get("name", "unknown")
            for arm_key, runs_list in (c.get("arms") or {}).items():
                for idx, r in enumerate(runs_list):
                    tp = r.get("tracePath")
                    if isinstance(tp, str) and Path(tp).is_file():
                        dest = traces_dir / f"{cname}__{arm_key}__{idx}.jsonl"
                        shutil.copyfile(tp, dest)
                        r["savedTracePath"] = str(dest)
        out_json.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return proc.returncode


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--arms",
        nargs="+",
        choices=["suite", "modular", "student"],
        default=["suite", "modular", "student"],
        help="Which evaluation arms to run",
    )
    parser.add_argument("--ablation", default="with-without", choices=["with-without", "none"])
    parser.add_argument("--judge-model", default="haiku")
    parser.add_argument("--model", default=None, help="Optional override model for agent runs")
    parser.add_argument("--max-cost-usd", default="2.00")
    parser.add_argument("--runs", type=int, default=1)
    parser.add_argument("-j", "--concurrency", type=int, default=2)
    parser.add_argument("--case", dest="case_glob", default=None, help="Optional case name glob")
    parser.add_argument("--cases", nargs="+", default=None, help="Optional explicit subset of case IDs to stage")
    parser.add_argument("--out-stem", default=None, help="Optional custom output filename stem")
    args = parser.parse_args()

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="edu-pilot-eval-") as tmp:
        tmp_root = Path(tmp)
        for arm in args.arms:
            stem = args.out_stem or f"claude-{arm}"
            if arm == "suite":
                cids = args.cases or EDUCATOR_CASES
                staged = stage_single_plugin("educator-toolkit", cids, tmp_root)
            elif arm == "modular":
                cids = args.cases or EDUCATOR_CASES
                staged = stage_modular_3pack_stack(cids, tmp_root)
            else:
                cids = args.cases or STUDENT_CASES
                staged = stage_single_plugin("edu-student", cids, tmp_root)
            out_json = RESULTS_DIR / f"{stem}.json"
            out_html = RESULTS_DIR / f"{stem}.html"

            rc = run_claude_eval(
                staged_dir=staged,
                out_json=out_json,
                out_report=out_html,
                ablation=args.ablation,
                judge_model=args.judge_model,
                max_cost_usd=args.max_cost_usd,
                runs=args.runs,
                concurrency=args.concurrency,
                model=args.model,
                case_glob=args.case_glob,
            )
            print(f"    [{arm}] exit code={rc}, json={out_json.exists()}")


if __name__ == "__main__":
    main()
