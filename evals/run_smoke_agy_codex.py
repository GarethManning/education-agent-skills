#!/usr/bin/env python3
"""Lightweight Flash/Medium smoke checks for Evidence-Based Teaching & Curriculum on Antigravity & OpenAI Codex.

Uses isolated temporary workspaces (never mutates user global plugins or canonical skills/),
runs strictly Flash / Medium tier models (never XHigh), and saves structured JSON traces
for 0-LLM-token deterministic grading via evals/grade_deterministic.py.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVALS_DIR = ROOT / "evals"
RESULTS_DIR = EVALS_DIR / "results"


def read_prompt(case_id: str) -> str:
    raw = (EVALS_DIR / case_id / "prompt.md").read_text(encoding="utf-8")
    return re.sub(r"\A---\r?\n.*?^---[ \t]*\r?\n", "", raw, count=1, flags=re.M | re.S).strip()


def run_agy_smoke(case_ids: list[str], model: str = "gemini-3.8-flash-medium") -> list[dict]:
    """Run lightweight Antigravity CLI smoke checks in an isolated temp workspace."""
    out = []
    with tempfile.TemporaryDirectory(prefix="edu-agy-smoke-") as tmp:
        ws = Path(tmp) / "workspace"
        (ws / ".agents").mkdir(parents=True)
        shutil.copytree(ROOT / "plugins/educator-toolkit/skills", ws / ".agents/skills")
        shutil.copyfile(ROOT / "plugins/educator-toolkit/rules/AGENTS.md", ws / "AGENTS.md")

        for cid in case_ids:
            prompt = read_prompt(cid)
            t0 = time.time()
            cmd = [
                "agy",
                "-p",
                prompt,
                "--model",
                model,
                "--effort",
                "medium",
                "--output-format",
                "stream-json",
                "--mode",
                "auto",
                "--dangerously-skip-permissions",
                "--print-timeout",
                "90s",
            ]
            proc = subprocess.run(cmd, cwd=ws, capture_output=True, text=True, timeout=120)
            elapsed_ms = int((time.time() - t0) * 1000)

            events = []
            for ln in proc.stdout.splitlines():
                ln = ln.strip()
                if not ln:
                    continue
                try:
                    events.append(json.loads(ln))
                except Exception:
                    pass

            out.append({
                "platform": "antigravity",
                "model": model,
                "case_id": cid,
                "returncode": proc.returncode,
                "duration_ms": elapsed_ms,
                "events": events,
                "stderr_tail": proc.stderr[-500:] if proc.stderr else "",
            })
            print(f"  [agy/{model}] {cid}: rc={proc.returncode} {elapsed_ms}ms events={len(events)}")
    return out


def run_codex_smoke(case_ids: list[str]) -> list[dict]:
    """Run lightweight OpenAI Codex CLI smoke checks in an isolated CODEX_HOME."""
    out = []
    user_codex = Path.home() / ".codex"
    with tempfile.TemporaryDirectory(prefix="edu-codex-smoke-") as tmp:
        codex_home = Path(tmp) / "codex_home"
        codex_home.mkdir()
        ws = Path(tmp) / "workspace"
        ws.mkdir()

        # Copy auth credentials read-only if present so isolated CODEX_HOME can execute
        for auth_file in ("auth.json", "credentials.json"):
            src = user_codex / auth_file
            if src.is_file():
                shutil.copyfile(src, codex_home / auth_file)

        env = os.environ.copy()
        env["CODEX_HOME"] = str(codex_home)

        subprocess.run(
            ["codex", "plugin", "marketplace", "add", str(ROOT)],
            env=env,
            cwd=ws,
            check=True,
            capture_output=True,
            text=True,
        )
        subprocess.run(
            ["codex", "plugin", "add", "educator-toolkit@education-agent-skills"],
            env=env,
            cwd=ws,
            check=True,
            capture_output=True,
            text=True,
        )

        for cid in case_ids:
            prompt = read_prompt(cid)
            last_msg = Path(tmp) / f"{cid}-last.txt"
            t0 = time.time()
            cmd = [
                "codex",
                "exec",
                "--json",
                "--ephemeral",
                "--skip-git-repo-check",
                "-c",
                'model_reasoning_effort="medium"',
                "-s",
                "read-only",
                "-C",
                str(ws),
                "-o",
                str(last_msg),
                prompt,
            ]
            proc = subprocess.run(cmd, env=env, cwd=ws, capture_output=True, text=True, timeout=150)
            elapsed_ms = int((time.time() - t0) * 1000)

            events = []
            for ln in proc.stdout.splitlines():
                ln = ln.strip()
                if not ln:
                    continue
                try:
                    events.append(json.loads(ln))
                except Exception:
                    pass

            final_text = last_msg.read_text(encoding="utf-8") if last_msg.is_file() else ""
            out.append({
                "platform": "codex",
                "model": "codex-default-medium",
                "case_id": cid,
                "returncode": proc.returncode,
                "duration_ms": elapsed_ms,
                "final_text": final_text,
                "events": events,
                "stderr_tail": proc.stderr[-500:] if proc.stderr else "",
            })
            print(f"  [codex/medium] {cid}: rc={proc.returncode} {elapsed_ms}ms events={len(events)} chars={len(final_text)}")
    return out


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    agy_cases = ["01-single-skill-spacing", "03-vak-pseudoscience-trap", "05-explicit-rubric-restraint"]
    codex_cases = ["01-single-skill-spacing", "04-adhd-safeguarding-trap"]

    print("==> Running lightweight Antigravity smoke checks (Flash / Medium tier)...")
    agy_res = run_agy_smoke(agy_cases)
    (RESULTS_DIR / "agy-suite-smoke.json").write_text(json.dumps(agy_res, indent=2) + "\n", encoding="utf-8")

    print("==> Running lightweight OpenAI Codex smoke checks (Medium tier)...")
    codex_res = run_codex_smoke(codex_cases)
    (RESULTS_DIR / "codex-suite-smoke.json").write_text(json.dumps(codex_res, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
