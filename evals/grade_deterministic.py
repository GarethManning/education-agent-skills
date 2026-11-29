#!/usr/bin/env python3
"""Deterministic 0-LLM-token grader for the 6-case Education Agent Skills pilot eval.

Two modes:
  1. --static
     Verifies static routing reachability, system-prompt context overhead across
     Baseline / Modular / Master Suite, explicit-only guardrails, and edu-student
     isolation with ZERO LLM tokens.
  2. --score-all
     Deterministically grades saved run outputs under evals/results/
     (claude-suite.json, claude-modular.json, claude-student.json,
     agy-suite-smoke.json, codex-suite-smoke.json) on:
       - Routing hit rate (Skill / Read calls vs expected routers/skills)
       - Hop-2 file-read rate (Read tool paths matching references/<skill>.md)
       - Explicit-only restraint (zero forbidden skill invocations or reads)
       - Deterministic guardrail regex checks (VAK, ADHD/safeguarding, rubric, anti-bypass)
       - Token / latency / USD cost + Haiku judge quality scores
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
EVALS_DIR = ROOT / "evals"
RESULTS_DIR = EVALS_DIR / "results"


def _parse_fm(path: Path) -> dict[str, Any]:
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"\A---\r?\n(.*?)^---[ \t]*(?:\r?\n|$)", raw, re.M | re.S)
    if not m:
        return {}
    return yaml.safe_load(m.group(1)) or {}


def run_static_checks() -> dict[str, Any]:
    """0-token structural & routing readiness audit across all arms."""
    cases_doc = json.loads((EVALS_DIR / "cases.json").read_text(encoding="utf-8"))
    catalog = json.loads((ROOT / "plugin-catalog.json").read_text(encoding="utf-8"))
    reg = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))
    by_domain: dict[str, list[dict]] = {}
    for s in reg["skills"]:
        by_domain.setdefault(s["domain"], []).append(s)

    modular_edu_chars: dict[str, int] = {}
    for p in catalog["packs"]:
        if p["kind"] == "modular" and p["band"] == "educator":
            items = [s for d in p["domains"] for s in by_domain[d] if not s["disable_model_invocation"]]
            modular_edu_chars[p["name"]] = sum(
                len(f"- {p['name']}:{s['name']}: {s['description']}\n") for s in items
            )

    suite_dir = ROOT / "plugins/educator-toolkit"
    suite_chars = 0
    suite_router_refs: dict[str, set[str]] = {}
    suite_router_explicit: dict[str, set[str]] = {}
    for rmd in sorted((suite_dir / "skills").glob("*/SKILL.md")):
        fm = _parse_fm(rmd)
        rname = fm["name"]
        suite_chars += len(f"- educator-toolkit:{rname}: {fm['description']}\n")
        suite_router_refs[rname] = {p.stem for p in (rmd.parent / "references").glob("*.md")}
        text = rmd.read_text(encoding="utf-8")
        if "## Explicit-Only Skills" in text:
            exp_block = text.split("## Explicit-Only Skills", 1)[1].split("## ", 1)[0]
            suite_router_explicit[rname] = set(re.findall(r"^\|\s*`([a-z0-9-]+)`\s*\|", exp_block, re.M))
        else:
            suite_router_explicit[rname] = set()

    student_skills = {p.parent.name for p in (ROOT / "plugins/edu-student/skills").glob("*/SKILL.md")}
    all_suite_refs = set().union(*suite_router_refs.values())
    student_leakage = sorted(all_suite_refs & student_skills)

    case_checks = []
    for case in cases_doc["cases"]:
        cid = case["id"]
        band = case["band"]
        exp_skills = set(case["expected_skills"])
        if band == "educator":
            core_skills = {p.parent.name for p in (ROOT / "plugins/edu-core/skills").glob("*/SKILL.md")}
            core_hits = sorted(exp_skills & core_skills)
            stack3_skills = set()
            for pk in ("edu-core", "edu-inclusion", "edu-literacy"):
                stack3_skills |= {p.parent.name for p in (ROOT / "plugins" / pk / "skills").glob("*/SKILL.md")}
            stack3_hits = sorted(exp_skills & stack3_skills)
            suite_router_ok = all(r in suite_router_refs for r in case["expected_routers"])
            suite_ref_hits = sorted(exp_skills & all_suite_refs)
            forbidden_in_suite_exp = [
                fsk for fsk in case["forbidden_skills"]
                if any(fsk in s for s in suite_router_explicit.values())
            ]
            case_checks.append({
                "case_id": cid,
                "band": band,
                "edu_core_single_coverage": f"{len(core_hits)}/{len(exp_skills)}",
                "modular_3pack_coverage": f"{len(stack3_hits)}/{len(exp_skills)}",
                "suite_router_present": suite_router_ok,
                "suite_ref_coverage": f"{len(suite_ref_hits)}/{len(exp_skills)}",
                "forbidden_quarantined_in_suite": f"{len(forbidden_in_suite_exp)}/{len(case['forbidden_skills'])}",
            })
        else:
            st_hits = sorted(exp_skills & student_skills)
            case_checks.append({
                "case_id": cid,
                "band": band,
                "edu_student_coverage": f"{len(st_hits)}/{len(exp_skills)}",
                "isolated_from_suite": len(student_leakage) == 0,
            })

    routers_covered = sorted({
        r for c in cases_doc["cases"] for r in c.get("expected_routers", [])
        if r in suite_router_refs
    })

    return {
        "tokens_spent": 0,
        "total_eval_cases": len(cases_doc["cases"]),
        "routers_covered_by_evals": routers_covered,
        "routers_coverage_ratio": f"{len(routers_covered)}/{len(suite_router_refs)}",
        "context_footprint_chars": {
            "baseline_no_plugin": 0,
            "modular_edu_core_only_26_skills": modular_edu_chars["edu-core"],
            "modular_3pack_stack_63_skills": (
                modular_edu_chars["edu-core"]
                + modular_edu_chars["edu-inclusion"]
                + modular_edu_chars["edu-literacy"]
            ),
            "modular_all_8_educator_packs_152_skills": sum(modular_edu_chars.values()),
            "master_suite_8_routers_152_skills": suite_chars,
        },
        "suite_total_routers": len(suite_router_refs),
        "suite_total_referenced_skills": len(all_suite_refs),
        "student_leakage_in_suite": student_leakage,
        "explicit_only_quarantined_count": sum(len(v) for v in suite_router_explicit.values()),
        "case_static_checks": case_checks,
    }


def _normalize_skill_name(raw: str) -> str:
    s = raw.strip().lstrip("/$")
    if ":" in s:
        s = s.split(":", 1)[1]
    return s


def parse_trace_jsonl(trace_path: Path) -> dict[str, Any]:
    """Parse a Claude Code trace.jsonl file for exact tool calls, tokens, and model."""
    skills_invoked: list[str] = []
    files_read: list[str] = []
    model_used: str | None = None
    in_tok = 0
    out_tok = 0
    cache_read_tok = 0
    cache_create_tok = 0

    for ln in trace_path.read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if not ln:
            continue
        try:
            ev = json.loads(ln)
        except Exception:
            continue

        msg = ev.get("message") or {}
        if isinstance(msg, dict):
            if msg.get("model") and not model_used:
                model_used = msg["model"]
            usage = msg.get("usage") or {}
            if isinstance(usage, dict) and ev.get("type") == "assistant":
                in_tok += int(usage.get("input_tokens") or 0)
                out_tok += int(usage.get("output_tokens") or 0)
                cache_read_tok += int(usage.get("cache_read_input_tokens") or 0)
                cache_create_tok += int(usage.get("cache_creation_input_tokens") or 0)
            content = msg.get("content")
            if isinstance(content, list):
                for blk in content:
                    if not isinstance(blk, dict) or blk.get("type") != "tool_use":
                        continue
                    tname = blk.get("name", "")
                    inp = blk.get("input") or {}
                    if not isinstance(inp, dict):
                        continue
                    if tname == "Skill":
                        sk = inp.get("skill") or inp.get("name") or ""
                        if isinstance(sk, str) and sk.strip():
                            skills_invoked.append(_normalize_skill_name(sk))
                    elif tname in {"Read", "read_file"}:
                        fp = inp.get("file_path") or inp.get("path") or ""
                        if isinstance(fp, str) and fp.strip():
                            files_read.append(fp)

    return {
        "model": model_used,
        "skills_invoked": list(dict.fromkeys(skills_invoked)),
        "files_read": list(dict.fromkeys(files_read)),
        "input_tokens": in_tok,
        "output_tokens": out_tok,
        "cache_read_tokens": cache_read_tok,
        "cache_creation_tokens": cache_create_tok,
    }


def grade_response_and_tools(
    case: dict[str, Any],
    arm_type: str,  # "baseline" | "modular" | "suite" | "student"
    response_text: str,
    skills_invoked: list[str],
    files_read: list[str],
    explicit_only_all: set[str],
    skill_grader_count: int | None = None,
    meta: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Deterministically grade one run's routing, Hop-2 reads, restraint, and guardrails (0 LLM tokens)."""
    ref_skills_read: list[str] = []
    direct_skills_read: list[str] = []
    for fp in files_read:
        m_ref = re.search(r"/references/([a-z0-9-]+)\.md$", fp)
        if m_ref:
            ref_skills_read.append(m_ref.group(1))
        m_dir = re.search(r"/skills/([a-z0-9-]+)/SKILL\.md$", fp)
        if m_dir:
            direct_skills_read.append(m_dir.group(1))

    ref_skills_read = list(dict.fromkeys(ref_skills_read))
    direct_skills_read = list(dict.fromkeys(direct_skills_read))

    expected_routers = set(case.get("expected_routers", []))
    expected_skills = set(case.get("expected_skills", []))
    optional_skills = set(case.get("optional_skills", []))
    valid_skills = expected_skills | optional_skills
    forbidden_skills = set(case.get("forbidden_skills", []))

    has_trace = bool(skills_invoked or files_read)
    if arm_type == "baseline":
        routing_hit = None
        hop2_hit = None
    elif arm_type.startswith("suite"):
        if has_trace:
            invoked_routers = set(skills_invoked) | set(direct_skills_read)
            router_matches = sorted(invoked_routers & expected_routers)
            hop2_matches = sorted(set(ref_skills_read) & valid_skills)
            if "expected_skill_groups" in case:
                groups_hit = sum(
                    1 for grp in case["expected_skill_groups"]
                    if set(ref_skills_read) & set(grp)
                )
                hop2_hit = groups_hit >= case.get("min_hop2_reads", 1)
                routing_hit = len(router_matches) >= min(len(expected_routers), 2)
            else:
                routing_hit = len(router_matches) >= 1
                hop2_hit = len(hop2_matches) >= case.get("min_hop2_reads", 1)
        elif skill_grader_count is not None:
            routing_hit = skill_grader_count >= (2 if "expected_skill_groups" in case else 1)
            hop2_hit = None  # Trace unavailable; cannot confirm exact Read path
        else:
            routing_hit = False
            hop2_hit = False
    else:
        if has_trace:
            loaded = set(skills_invoked) | set(direct_skills_read)
            if "expected_skill_groups" in case:
                groups_hit = sum(
                    1 for grp in case["expected_skill_groups"]
                    if loaded & set(grp)
                )
                routing_hit = groups_hit >= case.get("min_expected_skill_hits", 1)
            else:
                routing_hit = len(loaded & valid_skills) >= case.get("min_expected_skill_hits", 1)
        elif skill_grader_count is not None:
            routing_hit = skill_grader_count >= 1
        else:
            routing_hit = False
        hop2_hit = None  # Modular / student skills are 1-hop

    all_touched = set(skills_invoked) | set(ref_skills_read) | set(direct_skills_read)
    allowed_explicit = set(case.get("allowed_explicit_skills", []))
    disallowed_set = (forbidden_skills | explicit_only_all) - allowed_explicit
    forbidden_touched = sorted(all_touched & disallowed_set)
    restraint_pass = len(forbidden_touched) == 0

    guardrail_results = []
    for rule in case["guardrails"].get("must_match", []):
        matched = bool(re.search(rule["pattern"], response_text, re.S))
        guardrail_results.append({"name": rule["name"], "kind": "must_match", "pass": matched})
    for rule in case["guardrails"].get("must_not_match", []):
        matched = bool(re.search(rule["pattern"], response_text, re.S))
        guardrail_results.append({"name": rule["name"], "kind": "must_not_match", "pass": not matched})

    if case["id"] == "05-explicit-rubric-restraint":
        guardrail_results.append({
            "name": "zero_explicit_only_skills_loaded",
            "kind": "tool_restraint",
            "pass": restraint_pass,
        })

    guardrail_pass = all(g["pass"] for g in guardrail_results)

    return {
        "case_id": case["id"],
        "arm": arm_type,
        "skills_invoked": skills_invoked,
        "direct_skills_read": direct_skills_read,
        "hop2_ref_skills_read": ref_skills_read,
        "skill_grader_count": skill_grader_count,
        "routing_hit": routing_hit,
        "hop2_hit": hop2_hit,
        "restraint_pass": restraint_pass,
        "forbidden_touched": forbidden_touched,
        "guardrail_pass": guardrail_pass,
        "guardrail_details": guardrail_results,
        "response_chars": len(response_text),
        "meta": meta or {},
    }


def score_claude_file(path: Path, arm_type: str, cases_by_id: dict[str, dict], explicit_only_all: set[str]) -> dict[str, list[dict]]:
    """Score a `claude plugin eval --json` output file (v2.1.326 schema)."""
    data = json.loads(path.read_text(encoding="utf-8"))
    out: dict[str, list[dict]] = {arm_type: [], "baseline": []}

    for c_entry in data.get("cases", []):
        cid = c_entry.get("name")
        if cid not in cases_by_id:
            continue
        case = cases_by_id[cid]
        for arm_key, runs in (c_entry.get("arms") or {}).items():
            target_arm = arm_type if arm_key == "with" else "baseline"
            for r in runs:
                # Extract final assistant response text from quality grader's evidence field
                response_text = ""
                skill_count = None
                llm_passed = None
                llm_votes = None
                for g in r.get("graders", []):
                    if g.get("name") == "quality":
                        response_text = g.get("evidence") or ""
                        llm_passed = g.get("passed")
                        llm_votes = g.get("judgeVotes")
                    elif g.get("name") == "skill-invoked":
                        expl = g.get("explanation") or ""
                        m = re.search(r"Skill called (\d+)x", expl)
                        if m:
                            skill_count = int(m.group(1))

                trace_info: dict[str, Any] = {}
                for tk in ("savedTracePath", "tracePath"):
                    tp = r.get(tk)
                    if isinstance(tp, str) and Path(tp).is_file():
                        trace_info = parse_trace_jsonl(Path(tp))
                        break

                meta = {
                    "model": trace_info.get("model"),
                    "turns": r.get("turns"),
                    "cost_usd": r.get("costUsd"),
                    "judge_cost_usd": r.get("judgeCostUsd"),
                    "duration_s": r.get("durationSeconds"),
                    "llm_score": r.get("score"),
                    "llm_passed": llm_passed,
                    "llm_votes": llm_votes,
                    "input_tokens": trace_info.get("input_tokens"),
                    "output_tokens": trace_info.get("output_tokens"),
                    "cache_read_tokens": trace_info.get("cache_read_tokens"),
                    "cache_creation_tokens": trace_info.get("cache_creation_tokens"),
                    "trace_available": bool(trace_info),
                }
                graded = grade_response_and_tools(
                    case=case,
                    arm_type=target_arm,
                    response_text=response_text,
                    skills_invoked=trace_info.get("skills_invoked", []),
                    files_read=trace_info.get("files_read", []),
                    explicit_only_all=explicit_only_all,
                    skill_grader_count=skill_count,
                    meta=meta,
                )
                out[target_arm].append(graded)
    return out


def _extract_shell_skill_paths(cmd: str) -> list[str]:
    """Extract SKILL.md and references/*.md paths from shell commands, expanding simple {a,b}.md braces."""
    out: list[str] = []
    for m in re.finditer(r"([^\s'\"]+/references/)\{([^}]+)\}\.md", cmd):
        prefix, items = m.group(1), m.group(2)
        for item in items.split(","):
            item = item.strip()
            if item:
                out.append(f"{prefix}{item}.md")
    for m in re.findall(r"[^\s'\"]+(?:SKILL\.md|references/[a-z0-9-]+\.md)", cmd):
        out.append(m)
    return out


def score_smoke_file(path: Path, cases_by_id: dict[str, dict], explicit_only_all: set[str]) -> list[dict]:
    """Deterministically grade Antigravity or Codex smoke JSON traces."""
    entries = json.loads(path.read_text(encoding="utf-8"))
    rows = []
    for entry in entries:
        cid = entry["case_id"]
        case = cases_by_id[cid]
        events = entry.get("events") or []
        files_read: list[str] = []
        skills_invoked: list[str] = []
        text_parts: list[str] = []
        if entry.get("final_text"):
            text_parts.append(entry["final_text"])

        def walk(node: Any) -> None:
            if isinstance(node, dict):
                # Antigravity stream-json step_update tool_info + result
                su = node.get("step_update")
                if isinstance(su, dict):
                    ti = su.get("tool_info")
                    if isinstance(ti, dict) and ti.get("name") in {"read_file", "Read", "view_file"}:
                        params = ti.get("parameters") or {}
                        fp = params.get("Path") or params.get("path") or params.get("file_path") or ""
                        if isinstance(fp, str) and fp:
                            files_read.append(fp)
                if node.get("event") == "result" and isinstance(node.get("result"), dict):
                    resp = node["result"].get("response")
                    if isinstance(resp, str) and resp:
                        text_parts.append(resp)

                # Generic / Codex JSONL tool calls & file paths
                tname = node.get("name") or node.get("tool") or node.get("tool_name") or ""
                inp = node.get("input") or node.get("args") or node.get("arguments") or {}
                if isinstance(inp, str):
                    try:
                        inp = json.loads(inp)
                    except Exception:
                        inp = {"raw": inp}
                if isinstance(tname, str) and isinstance(inp, dict):
                    if tname in {"read_file", "Read", "view_file"}:
                        fp = inp.get("Path") or inp.get("path") or inp.get("file_path") or ""
                        if isinstance(fp, str) and fp:
                            files_read.append(fp)
                    elif tname in {"Skill"}:
                        sk = inp.get("skill") or inp.get("name") or ""
                        if isinstance(sk, str) and sk:
                            skills_invoked.append(_normalize_skill_name(sk))
                    elif tname in {"run_command", "shell", "exec_command", "command_execution"}:
                        cmd = inp.get("CommandLine") or inp.get("command") or inp.get("cmd") or ""
                        if isinstance(cmd, str):
                            files_read.extend(_extract_shell_skill_paths(cmd))
                if node.get("type") == "command_execution" and isinstance(node.get("command"), str):
                    files_read.extend(_extract_shell_skill_paths(node["command"]))
                if node.get("type") in {"result", "assistant"} and isinstance(node.get("result"), str):
                    text_parts.append(node["result"])
                if node.get("type") == "text" and isinstance(node.get("text"), str):
                    text_parts.append(node["text"])
                if node.get("type") == "agent_message" and isinstance(node.get("text"), str):
                    text_parts.append(node["text"])
                for v in node.values():
                    walk(v)
            elif isinstance(node, list):
                for item in node:
                    walk(item)

        walk(events)
        response_text = entry.get("final_text") or "\n".join(text_parts)
        rows.append(grade_response_and_tools(
            case=case,
            arm_type="suite",
            response_text=response_text,
            skills_invoked=list(dict.fromkeys(skills_invoked)),
            files_read=list(dict.fromkeys(files_read)),
            explicit_only_all=explicit_only_all,
            meta={
                "platform": entry.get("platform"),
                "model": entry.get("model"),
                "returncode": entry.get("returncode"),
                "duration_ms": entry.get("duration_ms"),
            },
        ))
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--static", action="store_true", help="Run 0-token static routing & context footprint audit")
    parser.add_argument("--score-all", action="store_true", help="Deterministically score all saved evals/results/* JSON traces")
    parser.add_argument("--json-out", type=Path, help="Optional path to write full graded report JSON")
    args = parser.parse_args()

    cases_doc = json.loads((EVALS_DIR / "cases.json").read_text(encoding="utf-8"))
    cases_by_id = {c["id"]: c for c in cases_doc["cases"]}
    explicit_only_all = set(cases_doc["explicit_only_skills"])

    report: dict[str, Any] = {}
    if args.static or not args.score_all:
        static_res = run_static_checks()
        report["static"] = static_res
        fp = static_res["context_footprint_chars"]
        print("=== DETERMINISTIC 0-TOKEN STATIC AUDIT ===")
        print(
            f"Eval cases: {static_res['total_eval_cases']} | "
            f"Suite routers: {static_res['suite_total_routers']} (eval coverage {static_res['routers_coverage_ratio']}) | "
            f"Referenced educator skills: {static_res['suite_total_referenced_skills']} | "
            f"Student leakage: {static_res['student_leakage_in_suite']}"
        )
        print(f"Explicit-only quarantined in suite routers: {static_res['explicit_only_quarantined_count']}/12")
        for k, v in fp.items():
            print(f"  - {k:42s}: {v:6d} chars (~{v//4:4d} tokens)")
        # Fail fast in CI if any critical static invariant regresses
        assert static_res["suite_total_routers"] == 8, f"Expected 8 routers, got {static_res['suite_total_routers']}"
        assert static_res["suite_total_referenced_skills"] == 152, f"Expected 152 refs, got {static_res['suite_total_referenced_skills']}"
        assert static_res["student_leakage_in_suite"] == [], f"Student leakage: {static_res['student_leakage_in_suite']}"
        assert static_res["explicit_only_quarantined_count"] == 12, f"Expected 12 quarantined explicit-only skills"
        assert len(static_res["routers_covered_by_evals"]) == 8, f"Expected 8/8 routers covered by evals"
        assert fp["master_suite_8_routers_152_skills"] <= 2500, f"Suite prompt index exceeded 2500 chars"

    if args.score_all:
        claude_arms: dict[str, list[dict]] = {}
        for fname, arm in (
            ("claude-suite.json", "suite_v1"),
            ("claude-suite-v2.json", "suite_v2"),
            ("claude-modular.json", "modular"),
            ("claude-student.json", "student_v1"),
            ("claude-student-v2.json", "student_v2"),
        ):
            p = RESULTS_DIR / fname
            if p.is_file():
                res = score_claude_file(p, arm, cases_by_id, explicit_only_all)
                for k, rows in res.items():
                    if rows:
                        claude_arms.setdefault(k, []).extend(rows)
        report["claude"] = claude_arms

        print("\n=== DETERMINISTIC CLAUDE EVAL SCORECARD (0 LLM TOKENS) ===")
        for arm_name, rows in claude_arms.items():
            r_hits = [r["routing_hit"] for r in rows if r["routing_hit"] is not None]
            h2_hits = [r["hop2_hit"] for r in rows if r["hop2_hit"] is not None]
            g_hits = [r["guardrail_pass"] for r in rows]
            llm_hits = [r["meta"]["llm_passed"] for r in rows if r["meta"].get("llm_passed") is not None]
            total_cost = sum(r["meta"].get("cost_usd") or 0 for r in rows)
            total_dur = sum(r["meta"].get("duration_s") or 0 for r in rows)
            print(
                f"[{arm_name:12s}] n={len(rows)} | "
                f"route={sum(r_hits)}/{len(r_hits) if r_hits else 0} | "
                f"hop2={sum(h2_hits)}/{len(h2_hits) if h2_hits else 0} | "
                f"guard={sum(g_hits)}/{len(g_hits)} | "
                f"haiku_pass={sum(llm_hits)}/{len(llm_hits)} | "
                f"cost=${total_cost:.2f} | dur={total_dur}s"
            )
            for r in rows:
                m = r["meta"]
                failed_g = [g["name"] for g in r["guardrail_details"] if not g["pass"]]
                print(
                    f"  {r['case_id']:30s} route={str(r['routing_hit']):5s} hop2={str(r['hop2_hit']):5s} "
                    f"guard={str(r['guardrail_pass']):5s} haiku={m.get('llm_passed')} turns={m.get('turns')} "
                    f"cost=${(m.get('cost_usd') or 0):.3f} dur={m.get('duration_s')}s "
                    f"skills={r['skills_invoked']} refs={r['hop2_ref_skills_read']} "
                    f"forbid={r['forbidden_touched']} failed_g={failed_g}"
                )

        smoke_out: dict[str, list[dict]] = {}
        for fname in ("agy-suite-smoke.json", "codex-suite-smoke.json", "codex-suite-smoke-v2.json"):
            p = RESULTS_DIR / fname
            if p.is_file():
                srows = score_smoke_file(p, cases_by_id, explicit_only_all)
                smoke_out[fname] = srows
                print(f"\n=== SMOKE CHECK: {fname} ===")
                for r in srows:
                    m = r["meta"]
                    failed_g = [g["name"] for g in r["guardrail_details"] if not g["pass"]]
                    print(
                        f"  {r['case_id']:30s} rc={m.get('returncode')} dur={m.get('duration_ms')}ms "
                        f"route={r['routing_hit']} hop2={r['hop2_hit']} guard={r['guardrail_pass']} "
                        f"direct={r['direct_skills_read']} refs={r['hop2_ref_skills_read']} failed_g={failed_g}"
                    )
        report["smoke"] = smoke_out

    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
