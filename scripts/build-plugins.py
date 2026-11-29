#!/usr/bin/env python3
"""Build deterministic multi-platform plugins (Antigravity, Claude, Claude Code, Codex).

Reads canonical skills/<domain>/<skill-name>/SKILL.md WITHOUT modifying them,
generates co-located zero-warning plugin bundles under plugins/<pack>/ plus
root marketplace catalogs (.claude-plugin/marketplace.json and
.agents/plugins/marketplace.json), and optionally packages deterministic
release ZIPs + Antigravity release marketplace.json into dist/releases/.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
import math
import re
import shutil
import struct
import tempfile
import zipfile
from pathlib import Path

import yaml

BUILD_PROFILE = "education-agent-skills-plugins-1"
RECEIPT_NAME = ".build-receipt.json"
RESOURCE_DIRS = ("references", "scripts", "assets", "agents")
AGENT_PLUGINS_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
ZIP_FIXED_DT = (1980, 1, 1, 0, 0, 0)

TRAILING_OUTER_SECTIONS = {
    "known limitations",
    "evaluative expertise and new teacher induction",
    "observer positionality and professional reflexivity",
    "limitations",
    "references",
}


class BuildError(ValueError):
    pass


class UniqueLoader(yaml.SafeLoader):
    pass


def _unique_mapping(loader, node):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node)
        if not isinstance(key, str) or key in result:
            raise BuildError("YAML keys must be unique strings")
        result[key] = loader.construct_object(value_node)
    return result


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _unique_mapping)


def _check_json_value(value) -> None:
    if value is None or type(value) in (str, bool, int):
        return
    if type(value) is float and math.isfinite(value):
        return
    if type(value) is list:
        for item in value:
            _check_json_value(item)
        return
    if type(value) is dict and all(isinstance(k, str) for k in value):
        for item in value.values():
            _check_json_value(item)
        return
    raise BuildError("Metadata must contain only finite JSON-compatible values")


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def json_bytes(value) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8")


def regular_files(directory: Path):
    """Yield regular files recursively; reject symlinks and special files."""
    for child in sorted(directory.iterdir()):
        if child.is_symlink():
            raise BuildError(f"Symlinks are unsupported: {child}")
        if child.is_dir():
            yield from regular_files(child)
        elif child.is_file():
            yield child
        else:
            raise BuildError(f"Unsupported non-regular file: {child}")


def read_markdown_frontmatter_bytes(raw: bytes, label: str) -> tuple[dict, bytes, bytes, bytes]:
    """Return (metadata, frontmatter_raw_with_delimiters, body_bytes, full_raw) from bytes."""
    match = re.match(rb"\A---\r?\n(.*?)^---[ \t]*(?:\r?\n|$)", raw, re.M | re.S)
    if not match:
        raise BuildError(f"{label}: expected YAML frontmatter")
    try:
        header_text = match.group(1).decode("utf-8")
        if any(isinstance(tok, yaml.tokens.AliasToken) for tok in yaml.scan(header_text)):
            raise BuildError(f"{label}: YAML aliases are unsupported")
        metadata = yaml.load(header_text, Loader=UniqueLoader)
        if not isinstance(metadata, dict):
            raise BuildError(f"{label}: frontmatter must be a mapping")
        _check_json_value(metadata)
    except (yaml.YAMLError, UnicodeError, TypeError) as err:
        raise BuildError(f"{label}: invalid YAML frontmatter: {err}") from err
    return metadata, raw[: match.end()], raw[match.end() :], raw


def read_markdown_frontmatter(path: Path) -> tuple[dict, bytes, bytes, bytes]:
    """Return (metadata, frontmatter_raw_with_delimiters, body_bytes, full_raw)."""
    return read_markdown_frontmatter_bytes(path.read_bytes(), str(path))


def validate_png(path: Path) -> tuple[int, int, int]:
    """Validate square PNG, 512..2048px, < 2 MiB (Claude Directory + Antigravity rules)."""
    if path.is_symlink() or not path.is_file():
        raise BuildError(f"Expected regular PNG icon: {path}")
    data = path.read_bytes()
    if len(data) >= 2 * 1024 * 1024:
        raise BuildError(f"Icon exceeds 2 MiB limit: {path} ({len(data)} bytes)")
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise BuildError(f"Invalid PNG file: {path}")
    width, height = struct.unpack(">II", data[16:24])
    if width != height or not (512 <= width <= 2048):
        raise BuildError(f"Icon must be square 512-2048px: {path} ({width}x{height})")
    return width, height, len(data)


def _scan_headings(text: str) -> list[dict]:
    """Return markdown headings (H1-H3) outside fenced code blocks with exact char offsets."""
    headings = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    offset = 0
    for line in text.splitlines(keepends=True):
        stripped = line.lstrip()
        fence_match = re.match(r"^(`{3,}|~{3,})", stripped)
        if fence_match:
            token = fence_match.group(1)
            if not in_fence:
                in_fence, fence_char, fence_len = True, token[0], len(token)
            elif token[0] == fence_char and len(token) >= fence_len and stripped[len(token) :].strip() == "":
                in_fence = False
        elif not in_fence:
            hm = re.match(r"^(#{1,3}) +(.+?)\s*$", line)
            if hm:
                headings.append({
                    "level": len(hm.group(1)),
                    "title": hm.group(2).strip(),
                    "start": offset,
                    "line_end": offset + len(line),
                })
        offset += len(line)
    return headings


def _trim_trailing_hr(text: str, start: int, end: int) -> int:
    chunk = text[start:end]
    sep_match = re.search(r"\r?\n---\s*\r?\n\Z", chunk)
    if sep_match:
        return start + sep_match.start() + 1
    return end


def _find_section_span(text: str, headings: list[dict], target_titles: set[str]) -> tuple[int, int, str, int] | None:
    """Find (start, end, title, level) for the first matching section."""
    for idx, h in enumerate(headings):
        low = h["title"].lower()
        if low in target_titles:
            level = h["level"]
            start = h["start"]
            end = len(text)
            for nxt in headings[idx + 1 :]:
                nxt_low = nxt["title"].lower()
                if low == "example output":
                    # Stop at ANY canonical outer trailing section regardless of H1/H2/H3 level
                    # (e.g. H3 `### Known Limitations` inside self-determined-project-design-protocol),
                    # while allowing nested example subheadings inside the example itself.
                    if nxt_low in TRAILING_OUTER_SECTIONS or nxt["level"] < level:
                        end = nxt["start"]
                        break
                elif nxt["level"] <= level:
                    end = nxt["start"]
                    break
            end = _trim_trailing_hr(text, start, end)
            return start, end, h["title"], level
    return None


def _rewrite_links_for_references_dir(chunk: str) -> str:
    """Rewrite markdown targets `](references/foo.md)` to sibling `](foo.md)` when inside references/."""
    return re.sub(r"\]\((?:\./)?references/([^)\s]+)\)", r"](\1)", chunk)


def _normalize_lines_for_lossless(text: str) -> list[str]:
    """Normalize rewritten sibling links back to canonical form for exact multiset verification."""
    norm = re.sub(r"\]\((?:\./)?references/([^)\s]+)\)", r"](\1)", text)
    return [ln for ln in norm.splitlines() if ln.strip()]


def split_oversized_body(
    skill_name: str,
    display_name: str,
    body_bytes: bytes,
    existing_refs: set[str],
    max_body_bytes: int,
) -> tuple[bytes, dict[str, bytes]]:
    """Deterministically and losslessly split SKILL.md bodies exceeding max_body_bytes.

    Preserves 100% of canonical prose across SKILL.md + references/*.md, keeps
    Known Limitations inline, preserves core prompts inline wherever possible,
    rewrites sibling links inside references/, and verifies multiset line parity.
    """
    if len(body_bytes) <= max_body_bytes:
        return body_bytes, {}

    text = body_bytes.decode("utf-8")
    extra_refs: dict[str, bytes] = {}

    def reserve_ref(filename: str) -> str:
        rel = f"references/{filename}"
        if rel in existing_refs or rel in extra_refs:
            raise BuildError(f"{skill_name}: generated reference collides with existing {rel}")
        return rel

    def extract_example_output(cur_text: str, skip_compact_stubs: bool) -> str:
        headings = _scan_headings(cur_text)
        span = _find_section_span(cur_text, headings, {"example output"})
        if not span:
            return cur_text
        start, end, title, level = span
        chunk = cur_text[start:end]
        # Avoid pointless 2-hop indirection when Example Output is already a compact stub
        # pointing to an existing canonical references/worked-*.md file.
        if skip_compact_stubs and len(chunk.encode("utf-8")) <= 3600 and "references/" in chunk:
            return cur_text
        ref_rel = reserve_ref("example-output.md")
        extra_refs[ref_rel] = _rewrite_links_for_references_dir(chunk).encode("utf-8")
        pointer = (
            f"{'#' * level} {title}\n\n"
            f"Read [{ref_rel}]({ref_rel}) for the full worked example output.\n\n"
        )
        return cur_text[:start] + pointer + cur_text[end:]

    # Stage 1: Move large Example Output sections verbatim to references/example-output.md
    text = extract_example_output(text, skip_compact_stubs=True)

    # Stage 2: If still > max_body_bytes, move Evidence Foundation (+ background essays) to references/evidence-foundation.md
    if len(text.encode("utf-8")) > max_body_bytes:
        ev_chunks: list[str] = []
        ref_rel = reserve_ref("evidence-foundation.md")
        for target_set in (
            {"evidence foundation"},
            {"evaluative expertise and new teacher induction"},
            {"observer positionality and professional reflexivity"},
        ):
            headings = _scan_headings(text)
            sp = _find_section_span(text, headings, target_set)
            if not sp:
                continue
            start, end, title, level = sp
            chunk = text[start:end]
            ev_chunks.append(_rewrite_links_for_references_dir(chunk))
            pointer = (
                f"{'#' * level} {title}\n\n"
                f"Read [{ref_rel}]({ref_rel}) for the complete evidence foundation and citations.\n\n"
            )
            text = text[:start] + pointer + text[end:]
            if len(text.encode("utf-8")) <= max_body_bytes:
                break
        if ev_chunks:
            extra_refs[ref_rel] = "".join(ev_chunks).encode("utf-8")

    # Stage 2b: If still > max_body_bytes and Example Output wasn't extracted yet, extract it now
    # (saves space without needing to move core Prompt content when avoidable).
    if len(text.encode("utf-8")) > max_body_bytes and "references/example-output.md" not in extra_refs:
        text = extract_example_output(text, skip_compact_stubs=False)

    # Stage 3: If STILL > max_body_bytes (deep multi-part frameworks), split strictly INSIDE
    # the `Prompt` section so Example Output, background essays, and Known Limitations stay inline!
    if len(text.encode("utf-8")) > max_body_bytes:
        ref_rel = reserve_ref("extended-guide.md")
        headings = _scan_headings(text)
        prompt_span = _find_section_span(text, headings, {"prompt"})
        if not prompt_span:
            raise BuildError(f"{skill_name}: unable to locate Prompt section for Stage-3 split")
        p_start, p_end, p_title, p_level = prompt_span
        p_header_end = next(h["line_end"] for h in headings if h["start"] == p_start)
        tail_text = text[p_end:]

        partial_directive = (
            f"\n> **MANDATORY:** Read [{ref_rel}]({ref_rel}) in full before generating output — "
            f"it contains the remaining prompt steps, dimensions, and required output format.\n\n"
        )
        full_directive = (
            f"\n> **MANDATORY:** Read [{ref_rel}]({ref_rel}) in full before generating output — "
            f"it contains the full prompt protocol and required output format.\n\n"
        )

        budget_partial = max_body_bytes - len(tail_text.encode("utf-8")) - len(partial_directive.encode("utf-8")) - 16
        # Candidate heading boundaries strictly inside the Prompt body (after `## Prompt` line)
        heading_splits = [
            h["start"] for h in headings
            if p_header_end < h["start"] < p_end
            and len(text[: h["start"]].encode("utf-8")) <= budget_partial
        ]

        # Also collect blank-line boundaries outside fenced code blocks inside the Prompt body
        para_splits = []
        in_fence = False
        fence_char = ""
        fence_len = 0
        pos = p_header_end
        for line in text[p_header_end:p_end].splitlines(keepends=True):
            stripped = line.lstrip()
            fm = re.match(r"^(`{3,}|~{3,})", stripped)
            if fm:
                tok = fm.group(1)
                if not in_fence:
                    in_fence, fence_char, fence_len = True, tok[0], len(tok)
                elif tok[0] == fence_char and len(tok) >= fence_len and stripped[len(tok) :].strip() == "":
                    in_fence = False
            elif not in_fence and line.strip() == "":
                cand = pos + len(line)
                if p_header_end < cand < p_end and len(text[:cand].encode("utf-8")) <= budget_partial:
                    # Only accept if meaningful non-whitespace prompt content precedes the split
                    if text[p_header_end:cand].strip():
                        para_splits.append(cand)
            pos += len(line)

        if heading_splits:
            split_at = max(heading_splits)
            directive = partial_directive
            is_full_prompt = False
        elif para_splits:
            split_at = max(para_splits)
            directive = partial_directive
            is_full_prompt = False
        else:
            # Prompt body is a single monolithic fenced block exceeding budget — move the full
            # prompt body verbatim with a contextual heading & accurate directive.
            split_at = p_header_end
            directive = full_directive
            is_full_prompt = True

        overflow_raw = _rewrite_links_for_references_dir(text[split_at:p_end])
        if not overflow_raw.lstrip().startswith("#"):
            subtitle = "Full Prompt Protocol" if is_full_prompt else "Extended Prompt Protocol"
            overflow_with_heading = f"# {display_name} — {subtitle}\n\n{overflow_raw.lstrip()}"
        else:
            overflow_with_heading = overflow_raw

        extra_refs[ref_rel] = overflow_with_heading.encode("utf-8")
        text = text[:split_at] + directive + tail_text

    new_body = text.encode("utf-8")
    if len(new_body) > max_body_bytes:
        raise BuildError(
            f"{skill_name}: body still exceeds {max_body_bytes}B after splitting ({len(new_body)}B)"
        )

    # Multiset lossless verification: every non-empty line in original body must occur
    # at least as many times across new SKILL.md + extracted references/*.md.
    orig_counts = Counter(_normalize_lines_for_lossless(body_bytes.decode("utf-8")))
    combined_counts = Counter(_normalize_lines_for_lossless(text))
    for ref_bytes in extra_refs.values():
        combined_counts.update(_normalize_lines_for_lossless(ref_bytes.decode("utf-8")))
    missing = [ln for ln, cnt in orig_counts.items() if combined_counts[ln] < cnt]
    if missing:
        raise BuildError(
            f"{skill_name}: lossless multiset check failed ({len(missing)} line deficits; first: {missing[0]!r})"
        )

    return new_body, extra_refs


def load_canonical_skills(root: Path) -> tuple[dict[str, list[dict]], dict[str, str]]:
    """Load all canonical skills/<domain>/<skill>/SKILL.md + resources without modifying them."""
    skills_root = root / "skills"
    if skills_root.is_symlink() or not skills_root.is_dir():
        raise BuildError("Expected regular skills/ directory")

    by_domain: dict[str, list[dict]] = {}
    sources: dict[str, str] = {}
    seen_names: set[str] = set()
    seen_ids: set[str] = set()

    for domain_dir in sorted(skills_root.iterdir()):
        if domain_dir.is_symlink():
            raise BuildError(f"Symlink domain directory unsupported: {domain_dir}")
        if not domain_dir.is_dir():
            continue
        domain_id = domain_dir.name
        domain_items = []
        for skill_dir in sorted(domain_dir.iterdir()):
            if skill_dir.is_symlink():
                raise BuildError(f"Symlink skill directory unsupported: {skill_dir}")
            skill_md = skill_dir / "SKILL.md"
            if not skill_dir.is_dir() or not skill_md.exists():
                continue
            if skill_md.is_symlink():
                raise BuildError(f"Symlink SKILL.md unsupported: {skill_md}")

            metadata, fm_raw, body_bytes, raw = read_markdown_frontmatter(skill_md)
            name = metadata.get("name")
            description = metadata.get("description")
            skill_id = metadata.get("skill_id")
            if (
                not isinstance(name, str)
                or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name)
                or len(name) > 64
                or name != skill_dir.name
            ):
                raise BuildError(f"Unsafe or mismatched skill name in {skill_md}")
            if not isinstance(description, str) or not description.strip() or len(description) > 1024:
                raise BuildError(f"Invalid description in {skill_md}")
            if not isinstance(skill_id, str) or not skill_id:
                raise BuildError(f"Missing skill_id in {skill_md}")
            if name in seen_names or skill_id in seen_ids:
                raise BuildError(f"Duplicate skill name or skill_id: {skill_md}")
            seen_names.add(name)
            seen_ids.add(skill_id)

            rel_md = str(skill_md.relative_to(root))
            sources[rel_md] = digest(raw)

            resources: dict[str, tuple[bytes, int]] = {}
            for rdir_name in RESOURCE_DIRS:
                rdir = skill_dir / rdir_name
                if rdir.is_symlink():
                    raise BuildError(f"Symlink resource dir unsupported: {rdir}")
                if not rdir.exists():
                    continue
                if not rdir.is_dir():
                    raise BuildError(f"Expected directory at {rdir}")
                for fpath in regular_files(rdir):
                    rel_res = str(fpath.relative_to(skill_dir))
                    data = fpath.read_bytes()
                    mode = fpath.stat().st_mode & 0o777
                    resources[rel_res] = (data, mode)
                    sources[str(fpath.relative_to(root))] = digest(data)

            domain_items.append({
                "name": name,
                "skill_id": skill_id,
                "domain": domain_id,
                "description": description,
                "display_name": metadata.get("skill_name") or name,
                "evidence_strength": str(metadata.get("evidence_strength") or "unknown"),
                "disable_model_invocation": bool(metadata.get("disable-model-invocation", False)),
                "fm_raw": fm_raw,
                "body_bytes": body_bytes,
                "raw": raw,
                "resources": resources,
            })
        if domain_items:
            by_domain[domain_id] = domain_items
    if not seen_names:
        raise BuildError("No canonical skills found")
    return by_domain, sources


def _md_cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ").strip()


def _rewrite_links_for_suite_reference(chunk: str, skill_name: str) -> str:
    """Rewrite markdown targets `](references/foo.md)` to `](<skill_name>/foo.md)` inside suite references/."""
    return re.sub(r"\]\((?:\./)?references/([^)\s]+)\)", rf"]({skill_name}/\1)", chunk)


def render_suite_router_skill(
    router: dict,
    source_pack: dict,
    router_skills: list[dict],
    source_rule_text: str,
    all_routers: list[dict],
    license_id: str,
) -> bytes:
    """Render a compact, high-signal 2-Hop specialty router SKILL.md for a suite pack."""
    rname = router["name"]
    rdesc = router["description"].strip()
    if len(rdesc) > 250:
        raise BuildError(f"Router {rname}: description exceeds 250 chars ({len(rdesc)})")

    auto_skills = [s for s in router_skills if not s["disable_model_invocation"]]
    explicit_skills = [s for s in router_skills if s["disable_model_invocation"]]

    fm = yaml.safe_dump(
        {
            "name": rname,
            "description": rdesc,
            "license": license_id,
        },
        sort_keys=False,
        allow_unicode=True,
        width=1000,
    )

    lines = [
        "---",
        fm.rstrip("\n"),
        "---",
        "",
        f"# {source_pack['displayName']} — Specialty Router",
        "",
        f"Routes to **{len(router_skills)} canonical educator skills** ({len(auto_skills)} auto-eligible"
        + (f", {len(explicit_skills)} explicit-only" if explicit_skills else "")
        + f") originally grouped in `{source_pack['name']}`.",
        "",
        "## MANDATORY 2-Hop Execution Protocol",
        "",
        "1. **Select 1–3 matching skill(s)** from the routing index below (and check companion routers below if the request spans domains).",
        "2. **MANDATORY HOP-2 FILE READ — DO NOT SKIP:** Before drafting ANY lesson, unit, rubric, audit, or advice, use your file-read tool (`Read`) to open the exact `references/<skill-name>.md` file(s) below (plus any worked-example files linked inside them). **Never improvise or summarize a skill's protocol from the 1-line index alone** — full research citations, protocol steps, guardrails, and output schemas live only in `references/`.",
        "3. **Honour explicit-only restraint:** Never read or apply skills listed under **Explicit-Only Skills** during routine requests unless the user explicitly names that skill/framework or confirms after you offer it.",
        "4. **Apply core pedagogical integrity & evidence honesty:** Reject pseudoscience (never design around Learning Styles/VAK, Dale's Pyramid, Brain Gym, Left/Right-Brain, or Bloom's as a quality ladder — pivot helpfully to Dual Coding or UDL, and include a 2-line diplomatic heads-up script upfront whenever overriding a principal/SLT request). Never diagnose ADHD, dyslexia, autism, anxiety, or trauma, never generate parent diagnostic checklists, never delay SENCO/safeguarding/IEP referrals (and never promise secrecy on disclosures), and flag identifiable student PII. Cite exact named author/year sources and `evidence_strength` from loaded reference file(s), flagging anything recalled from memory for verification; explicitly label rules of thumb (talk-time %, regrouping cadence, class proportions) as *practitioner heuristics*, never as empirical findings.",
        "5. **Monday-morning excellence, silent Red-Pen Self-Audit & 1-click next steps:** (a) **Concise, self-contained & human-voiced:** deliver every requested artefact cleanly in ~550–900 words for a single lesson, audit, or 30-min PD (expand only for multi-week units or multi-pack combos) with a tight 4–6 bullet `## Teacher Notes & Evidence` block at the end. **Never mention internal files, skill folders, or 'loaded references' in teacher-facing prose.** For student-facing handouts (rubrics, checklists, sentence frames), start directly with the print-ready handout, followed by `---` and `## Teacher Notes & Evidence (Do Not Print for Students)`. (b) **Walk the talk & zero-flattery audits:** enact the learning science you cite (if rejecting novice discovery via Cognitive Load Theory/worked examples, put explicit modelling within the first 10–15 minutes); on lesson audits, fix fatal factual/alignment errors on line 1 without contradictory praise, and check the matching subject router (e.g. `historical-thinking-sources` for History — actively using web search when available to fetch a real, verifiable public-archive excerpt + URL from IWM, National Archives, Library of Congress, or Digital Inquiry Group rather than leaving overnight prep). (c) **MANDATORY SILENT RED-PEN SELF-AUDIT BEFORE SENDING:** Silently verify and fix four things before outputting: (1) *Zero unfinished promises* — actually write inline every short email, claims card, help-envelope hint, or 2-sentence modelled opening you mention (including urgent immediate communications, e.g. for currently flagged students, not only next-term policy); (2) *Internal consistency* — group sizes match role counts (or explain how roles combine for groups of 3), emails match the assessment plan below (no 'all students' vs '20% sample' contradiction), and timing totals reconcile with realistic exit-ticket minutes; (3) *Worked-example alignment* — teacher modelling includes the **exact hardest structural feature** students face in the target task (e.g. a minus sign if the student problem has a minus sign); (4) *Subject-specialist fact check* — every MCQ has **one** unambiguous correct answer (unless marked *select all that apply*), maths/science keys are strictly accurate (clean numbers, domain restrictions for all, substitution disproves but never proves, no coloured-overlay dyslexia myths), and no categorical overstatements slip in. (d) **1-click next steps:** end with 2–3 crisp, numbered follow-ups (`Reply 1 to...`, `Reply 2 to...`) so the educator can grab printable handouts, slide decks, graphic organisers, or adapt to their class profile/period length in one turn. (e) **Classroom resource craft (slides, handouts & graphic organisers):** when asked for slides, worksheets, or graphic organisers, use the host client's best native output (Artifact, printable HTML, `.pptx`/`.docx`, or clean Markdown). For **slides** (Mayer's Multimedia Learning & Dual Coding): max ~30 words per slide, 1 core idea + 1 clean visual/diagram cue or worked step (zero bullet walls or decorative clutter — Coherence & Redundancy principles), high-contrast left-aligned readable layout, put all teacher talk scripts, timings, and cold-call prompts in **Speaker Notes**, and include a retrieval opener slide plus at least one mid-lesson check-for-understanding slide. For **student handouts & graphic organisers** (UDL & Spatial Contiguity): start directly with the airy, print-ready student page (1 page per task where feasible, generous writing room, left-aligned scannable headings, labels placed right next to diagrams, inline EAL word bank/frames where helpful, zero teacher meta-text), followed by a `---` page break and `## Answer Key & Teacher Notes (Do Not Print for Students)`.",
        "",
        "## Routing Index (Auto-Eligible Skills)",
        "",
        "| Skill | Evidence | When to Use | Reference File |",
        "| --- | --- | --- | --- |",
    ]

    for s in auto_skills:
        ev = s["evidence_strength"].replace("-", " ").title()
        ref = f"references/{s['name']}.md"
        lines.append(f"| `{s['name']}` | {ev} | {_md_cell(s['description'])} | [{ref}]({ref}) |")
    lines.append("")

    if explicit_skills:
        lines.extend([
            "## Explicit-Only Skills (DO NOT Auto-Invoke)",
            "",
            "> **STOP — Restraint Rule:** Do **not** read or apply these specialised skills for general/everyday requests (e.g., a standard classroom rubric uses `criterion-referenced-rubric-generator` in `classroom-teaching-assessment`, NOT an explicit-only Domain-15 rubric designer). Only open these files if the user explicitly names the skill/framework or confirms after you offer the option.",
            "",
            "| Explicit-Only Skill | Evidence | Only Use When Explicitly Requested | Reference File |",
            "| --- | --- | --- | --- |",
        ])
        for s in explicit_skills:
            ev = s["evidence_strength"].replace("-", " ").title()
            ref = f"references/{s['name']}.md"
            lines.append(f"| `{s['name']}` | {ev} | {_md_cell(s['description'])} | [{ref}]({ref}) |")
        lines.append("")

    rule_body = re.sub(r"^##\s+.*\n+", "", source_rule_text.strip())
    if rule_body:
        lines.extend([
            "## Specialty Guardrails & Disambiguation",
            "",
            rule_body,
            "",
        ])

    companions = [r["name"] for r in all_routers if r["name"] != rname]
    lines.extend([
        "## Companion Specialty Routers in This Suite",
        "",
        "For cross-domain tasks, combine with: " + ", ".join(f"`{c}`" for c in companions) + ".",
        "",
        "> **Two-Room Rule:** This suite covers Educator Domains 1–19 (152 skills) only. Live learner coaching (`edu-student`, Domain 20) stays strictly separate in a dedicated learner workspace.",
        "",
    ])

    return ("\n".join(lines)).encode("utf-8")


def render_pack_readme(
    marketplace: dict,
    pack: dict,
    pack_skills: list[dict],
    agents_info: list[tuple[str, str]],
    split_skills: list[str],
) -> str:
    name = pack["name"]
    gh_repo = marketplace["github_repo"]
    homepage = marketplace["homepage"]
    version = marketplace["version"]
    domains_sorted = sorted({s["domain"] for s in pack_skills})
    explicit_only = [s for s in pack_skills if s["disable_model_invocation"]]

    is_suite = pack.get("kind") == "suite"
    if is_suite:
        router_count = len(pack.get("routers", []))
        skills_summary = f"{router_count} top-level specialty routers -> {len(pack_skills)} canonical educator skills in `references/` across {len(domains_sorted)} domain(s)"
    else:
        skills_summary = f"{len(pack_skills)} skills across {len(domains_sorted)} domain(s)"

    lines = [
        f"# {pack['displayName']}",
        "",
        pack["description"],
        "",
        f"- **Plugin ID:** `{name}` (v{version})",
        f"- **Included Skills:** {skills_summary}",
        f"- **Best For:** {pack['audience']}",
        f"- **Licence:** {marketplace['license']}",
        "",
    ]

    if is_suite:
        lines.extend([
            "> **Two-Room Rule & 2-Hop Progressive Disclosure:** This all-in-one educator plugin installs **8 lightweight specialty routers** + **4 specialist agents** pointing on demand to all **152 canonical educator skills** (Domains 1–19) inside `references/`. Live student coaching (`edu-student`, Domain 20) remains **strictly separate** in a dedicated learner workspace.",
            "",
        ])
    elif pack.get("isolated"):
        lines.extend([
            "> **IMPORTANT — Standalone Learner Mode Only:** Install `edu-student` alone in a dedicated learner workspace or project. Do **not** combine it with educator plugins (`educator-toolkit`, `edu-core`, `edu-inclusion`, etc.) in the same student-facing space.",
            "",
        ])
    elif pack.get("legacy"):
        lines.extend([
            "> **Compatibility Bundle Notice:** This complete bundle includes all 165 skills (including student-facing Domain 20) so existing v3.1.0 setups and offline mirrors continue working unchanged. For everyday teaching, install `educator-toolkit` instead (or pick optional modular packs) to keep context lightweight and keep `edu-student` strictly separate.",
            "",
        ])
    elif pack.get("optIn"):
        lines.extend([
            "> **Opt-In Practitioner & Systems Pack:** Domain-15 frameworks (Manning competency bands/rubrics, SEEDS, H3Uni methods, and the 5 pathway orchestrators) are transparently labelled *Original practitioner* or *Emerging* frameworks rather than meta-analytically validated interventions.",
            "",
        ])

    if name == "edu-inclusion":
        lines.extend([
            "> **Non-Clinical & Safeguarding Boundary:** These skills support inclusive classroom design, belonging, and trauma-informed routines — they are **not** clinical tools. They never diagnose ADHD, dyslexia, autism, or trauma, and never replace IEPs, legal accommodations, or specialist/safeguarding referrals.",
            "",
        ])

    if name in {"edu-core", "edu-leadership", "edu-systems"}:
        lines.extend([
            "> **Choosing Between Curriculum & Assessment Packs:** Everyday unit plans, marking rubrics, and validity checks → **`edu-core`**; statutory coverage audits, crosswalks, PD, and coaching → **`edu-leadership`**; Manning competency bands, single-point/5-level rubrics, and pathway menus → **`edu-systems`** (opt-in).",
            "",
        ])

    lines.extend([
        "## How to Install",
        "",
        "### Claude Desktop & CoWork (No Terminal Required)",
        "",
        f"1. Open **Claude → Plugins → Add from GitHub** and paste `{homepage}`.",
        f"2. Turn on **`{name}`**" + (" (alone in a dedicated learner workspace)." if pack.get("isolated") else " (leave `edu-student` off in teacher workspaces)."),
        f"3. Alternatively, download `{name}` from the [GitHub Releases page]({homepage}/releases) and click **Upload plugin**.",
        "",
        "**Claude Code (command line):**",
        "",
        "```text",
        f"/plugin install {name} --marketplace {gh_repo}",
        "```",
        "",
        "### Google Antigravity (App, IDE & CLI)",
        "",
        f"- **Antigravity App / IDE:** Install from the Antigravity Marketplace once published, or paste the one-line command below in the Antigravity terminal and open **Customizations → Installed** to launch the starter prompts.",
        "",
        "```bash",
        f"agy plugin install https://github.com/{gh_repo}/tree/main/plugins/{name}",
        "```",
        "",
        "### OpenAI Codex (App & CLI)",
        "",
        f"- **Codex App:** Open **Plugins / Marketplace**, add `{gh_repo}`, enable **`{name}`**, and start a new session.",
        "- **Codex CLI (optional):**",
        "",
        "```bash",
        f"codex plugin marketplace add {gh_repo}",
        f"codex plugin add {name}@{marketplace['name']}",
        "```",
        "",
        "## Try These Starter Prompts",
        "",
    ])
    for prompt in pack["suggestedPrompts"]:
        lines.append(f"- *\"{prompt}\"*")
    lines.append("")

    if agents_info:
        lines.extend(["## Included Custom Agent", ""])
        for aname, adesc in agents_info:
            lines.append(f"- **`{aname}`** — {adesc} *(Select in Antigravity's agent picker or invoke in Claude Code.)*")
        lines.append("")

    if pack.get("isolated"):
        lines.extend([
            "## For Teachers & Parents: Setting Up Study Mode Safely",
            "",
            "- **Two-Room Rule:** Create a separate Workspace or Project named *Study Coach* with **only** `edu-student` enabled so learners never mix coaching gates with teacher authoring tools.",
            "- **Pedagogical guardrail, not a cheat-proof lockdown:** This plugin coaches desirable difficulty inside the session, but students can still switch chats or turn plugins off — pair it with unassisted in-class checks.",
            "- **Age & privacy:** Check school/family policies for under-13/under-16 AI accounts and remind learners not to enter personal or sensitive details.",
            "- **Multi-session skills:** There is no built-in cross-session memory; for `fading-manager` or `weekly-agency-review`, learners can paste a brief summary of their previous session.",
            "",
        ])

    if explicit_only:
        lines.extend([
            "## On-Demand (Explicit-Only) Skills",
            "",
            f"These specialised workflows do **not** trigger automatically during everyday chats so they never derail routine planning. Ask for them explicitly by name — or invoke `/{name}:<skill>` in Claude Code or `$<skill>` in Codex:",
            "",
        ])
        for s in explicit_only:
            extra = " *(currently calibrated for wellbeing/SEL — adapt roles for other subjects)*" if s["name"] == "panel-review" else ""
            lines.append(f"- **{s['display_name']}** (`{s['name']}`){extra}")
        lines.append("")

    lines.extend([
        "## What's Inside",
        "",
        "| Skill | Evidence | What It Helps You Do |",
        "| --- | --- | --- |",
    ])
    for s in pack_skills:
        ev = s["evidence_strength"].replace("-", " ").title()
        lines.append(f"| **{s['display_name']}** (`{s['name']}`) | {ev} | {_md_cell(s['description'])} |")
    lines.append("")

    judgement_line = (
        "- **Learner & educator judgement central:** AI coaching prompts are study supports, not formal assessment or empirically validated interventions."
        if pack.get("isolated")
        else "- **Educator judgement central:** AI-drafted materials are starting points for professional review, not empirically validated interventions."
    )
    lines.extend([
        "## Evidence, Privacy & Limitations",
        "",
        f"- **Honest evidence ratings:** Every skill is transparently rated `Strong`, `Moderate`, `Emerging`, or `Original` practitioner framework, and documents known limitations. See [Skill Quality]({homepage}/blob/main/docs/SKILL_QUALITY.md) and [What We Exclude (No VAK / Learning Styles)]({homepage}/blob/main/docs/EXCLUSIONS.md).",
        judgement_line,
        "- **Student privacy:** Never paste identifiable student names, IEP/medical files, or safeguarding records into AI chats.",
        f"- **Full catalog & persona picker:** See [docs/PLUGINS.md]({homepage}/blob/main/docs/PLUGINS.md).",
        "",
        "<details>",
        "<summary>Maintainer & technical notes</summary>",
        "",
        f"Generated deterministically from [GarethManning/education-agent-skills]({homepage}). Do not hand-edit files inside `plugins/{name}/`; edit canonical sources and run `python3 scripts/build-plugins.py`.",
    ])
    if split_skills:
        lines.append(
            f"{len(split_skills)} long skill guide(s) have worked examples, evidence essays, or extended prompt templates placed verbatim in `references/` to fit Antigravity's 24,000-byte inline limit with zero content loss."
        )
    lines.extend(["", "</details>", ""])
    return "\n".join(lines)


def _assert_not_symlink(path: Path) -> None:
    if path.is_symlink():
        raise BuildError(f"Refusing symlink path: {path}")


def check_existing_receipt(root: Path, force: bool) -> None:
    """Refuse to overwrite unowned or hand-edited generated outputs unless --force."""
    plugins_dir = root / "plugins"
    _assert_not_symlink(plugins_dir)
    for rel in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
        _assert_not_symlink(root / rel)
    if not plugins_dir.exists() or force:
        return
    receipt_path = plugins_dir / RECEIPT_NAME
    _assert_not_symlink(receipt_path)
    if not receipt_path.is_file():
        raise BuildError("Refusing to replace plugins/ without .build-receipt.json (pass --force if intentional)")
    try:
        receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    except (ValueError, OSError) as err:
        raise BuildError("Invalid plugins/.build-receipt.json") from err
    if receipt.get("profile") != BUILD_PROFILE:
        raise BuildError("Unrecognized plugins/.build-receipt.json profile")
    recorded = receipt.get("generated_files", {})
    actual = collect_generated_hashes(root, plugins_dir)
    if recorded != actual:
        raise BuildError(
            "Refusing to overwrite modified or unowned files under plugins/ or marketplace.json "
            "(pass --force to rebuild)"
        )


def collect_generated_hashes(root: Path, plugins_dir: Path) -> dict[str, str]:
    files: dict[str, str] = {}
    _assert_not_symlink(plugins_dir)
    if plugins_dir.exists():
        if not plugins_dir.is_dir():
            raise BuildError(f"Expected directory at {plugins_dir}")
        for path in regular_files(plugins_dir):
            if path == plugins_dir / RECEIPT_NAME:
                continue
            files[str(path.relative_to(root))] = digest(path.read_bytes())
    for rel in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
        p = root / rel
        _assert_not_symlink(p)
        if p.exists():
            if not p.is_file():
                raise BuildError(f"Expected regular file at {p}")
            files[rel] = digest(p.read_bytes())
    return dict(sorted(files.items()))


def stage_build(root: Path, stage_root: Path) -> tuple[dict, dict[str, dict]]:
    """Build all plugins + marketplaces into stage_root and return (receipt, pack_summaries)."""
    catalog_path = root / "plugin-catalog.json"
    _assert_not_symlink(catalog_path)
    if not catalog_path.is_file():
        raise BuildError("Missing plugin-catalog.json")
    catalog_raw = catalog_path.read_bytes()
    catalog = json.loads(catalog_raw.decode("utf-8"))

    marketplace = catalog["marketplace"]
    defaults = catalog["defaults"]
    packs = catalog["packs"]
    max_body = int(defaults.get("max_skill_body_bytes", 24000))
    max_rules = int(defaults.get("max_rules_bytes", 2000))

    license_path = root / "LICENSE"
    _assert_not_symlink(license_path)
    if not license_path.is_file():
        raise BuildError("Missing root LICENSE")
    license_bytes = license_path.read_bytes()

    by_domain, sources = load_canonical_skills(root)
    sources["plugin-catalog.json"] = digest(catalog_raw)
    sources["LICENSE"] = digest(license_bytes)
    all_domains = set(by_domain.keys())
    all_skill_names = {s["name"] for items in by_domain.values() for s in items}

    seen_pack_names: set[str] = set()
    modular_domains: set[str] = set()
    modular_skills: set[str] = set()
    modular_agents: set[str] = set()

    claude_market_plugins = []
    codex_market_plugins = []
    pack_summaries: dict[str, dict] = {}
    stage_plugins = stage_root / "plugins"
    stage_plugins.mkdir(parents=True, exist_ok=True)

    packs_by_name = {p["name"]: p for p in packs}

    for pack in packs:
        pname = pack["name"]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", pname):
            raise BuildError(f"Invalid pack name: {pname}")
        if pname in seen_pack_names:
            raise BuildError(f"Duplicate pack name: {pname}")
        seen_pack_names.add(pname)

        prompts = pack.get("suggestedPrompts", [])
        if not isinstance(prompts, list) or len(prompts) != 3 or not all(isinstance(p, str) and p.strip() for p in prompts):
            raise BuildError(f"{pname}: suggestedPrompts must contain exactly 3 non-empty strings")

        declared_domains = pack.get("domains", [])
        if declared_domains == ["*"]:
            selected_domains = sorted(all_domains)
        else:
            unknown = set(declared_domains) - all_domains
            if unknown:
                raise BuildError(f"{pname}: unknown domains {sorted(unknown)}")
            selected_domains = list(declared_domains)

        pack_skills = sorted(
            [s for d in selected_domains for s in by_domain[d]],
            key=lambda s: s["name"],
        )
        if not pack_skills:
            raise BuildError(f"{pname}: resolved to zero skills")

        if pack.get("kind") == "modular":
            overlap_d = modular_domains.intersection(selected_domains)
            if overlap_d:
                raise BuildError(f"{pname}: domain overlap across modular packs: {sorted(overlap_d)}")
            modular_domains.update(selected_domains)
            for s in pack_skills:
                if s["name"] in modular_skills:
                    raise BuildError(f"{pname}: skill overlap across modular packs: {s['name']}")
                modular_skills.add(s["name"])

        pack_dir = stage_plugins / pname
        (pack_dir / ".claude-plugin").mkdir(parents=True)
        (pack_dir / ".codex-plugin").mkdir(parents=True)
        (pack_dir / "assets").mkdir(parents=True)
        (pack_dir / "skills").mkdir(parents=True)

        icon_png_src = root / pack["icon_png"]
        icon_svg_src = root / pack["icon_svg"]
        validate_png(icon_png_src)
        _assert_not_symlink(icon_svg_src)
        if not icon_svg_src.is_file():
            raise BuildError(f"Missing SVG icon: {icon_svg_src}")
        png_bytes = icon_png_src.read_bytes()
        svg_bytes = icon_svg_src.read_bytes()
        sources[pack["icon_png"]] = digest(png_bytes)
        sources[pack["icon_svg"]] = digest(svg_bytes)
        (pack_dir / "assets/icon.png").write_bytes(png_bytes)
        (pack_dir / "assets/icon.svg").write_bytes(svg_bytes)

        rule_parts = []
        for rule_rel in pack.get("rules", []):
            rpath = root / rule_rel
            _assert_not_symlink(rpath)
            if not rpath.is_file():
                raise BuildError(f"Missing rule file: {rpath}")
            rdata = rpath.read_bytes()
            sources[rule_rel] = digest(rdata)
            rule_parts.append(rdata.decode("utf-8").strip())
        if rule_parts:
            combined_rules = ("\n\n".join(rule_parts) + "\n").encode("utf-8")
            if combined_rules.startswith(b"---"):
                raise BuildError(f"{pname}: rules/AGENTS.md must not have YAML frontmatter")
            if len(combined_rules) > max_rules:
                raise BuildError(
                    f"{pname}: rules/AGENTS.md exceeds {max_rules}B cap ({len(combined_rules)}B)"
                )
            (pack_dir / "rules").mkdir(parents=True)
            (pack_dir / "rules/AGENTS.md").write_bytes(combined_rules)

        agents_info: list[tuple[str, str]] = []
        for agent_rel in pack.get("agents", []):
            apath = root / agent_rel
            _assert_not_symlink(apath)
            if not apath.is_file():
                raise BuildError(f"Missing agent file: {apath}")
            ameta, _, _, araw = read_markdown_frontmatter(apath)
            aname = ameta.get("name")
            adesc = ameta.get("description")
            if aname != apath.stem or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", str(aname)):
                raise BuildError(f"Agent name must match filename stem in {apath}")
            if not isinstance(adesc, str) or not adesc.strip():
                raise BuildError(f"Agent missing description in {apath}")
            if pack.get("kind") == "modular":
                if aname in modular_agents:
                    raise BuildError(f"Duplicate agent name across modular packs: {aname}")
                modular_agents.add(aname)
            sources[agent_rel] = digest(araw)
            (pack_dir / "agents").mkdir(exist_ok=True)
            (pack_dir / "agents" / apath.name).write_bytes(araw)
            agents_info.append((aname, adesc.strip()))

        split_skills = []
        if pack.get("kind") == "suite":
            routers = pack.get("routers", [])
            if not routers:
                raise BuildError(f"{pname}: suite pack must declare non-empty routers list")
            if "student-learning" in selected_domains:
                raise BuildError(f"{pname}: suite pack must strictly exclude student-learning (Domain 20)")

            suite_covered_skills: set[str] = set()
            seen_router_names: set[str] = set()
            for router in routers:
                rname = router["name"]
                if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", rname) or len(rname) > 64:
                    raise BuildError(f"{pname}: invalid router skill name: {rname}")
                if rname in seen_router_names or rname in all_skill_names:
                    raise BuildError(f"{pname}: duplicate or colliding router name: {rname}")
                seen_router_names.add(rname)

                src_pack_name = router["sourcePack"]
                if src_pack_name not in packs_by_name:
                    raise BuildError(f"{pname}: router {rname} references unknown sourcePack {src_pack_name}")
                src_pack = packs_by_name[src_pack_name]
                if src_pack.get("kind") != "modular" or src_pack.get("band") != "educator":
                    raise BuildError(f"{pname}: router {rname} sourcePack {src_pack_name} must be an educator modular pack")

                router_skills = sorted(
                    [s for d in src_pack["domains"] for s in by_domain[d]],
                    key=lambda s: s["name"],
                )
                src_rule_parts = []
                for rr in src_pack.get("rules", []):
                    if rr.endswith("core-evidence.md"):
                        continue
                    rpath = root / rr
                    _assert_not_symlink(rpath)
                    rdata = rpath.read_bytes()
                    sources[rr] = digest(rdata)
                    src_rule_parts.append(rdata.decode("utf-8").strip())
                src_rule_text = "\n\n".join(src_rule_parts)

                rdir = pack_dir / "skills" / rname
                refs_dir = rdir / "references"
                refs_dir.mkdir(parents=True)

                router_md_bytes = render_suite_router_skill(
                    router=router,
                    source_pack=src_pack,
                    router_skills=router_skills,
                    source_rule_text=src_rule_text,
                    all_routers=routers,
                    license_id=marketplace["license"],
                )
                _, _, router_body, _ = read_markdown_frontmatter_bytes(router_md_bytes, f"{pname}/{rname}/SKILL.md")
                if len(router_body) > max_body:
                    raise BuildError(
                        f"{pname}/{rname}: router SKILL.md body exceeds {max_body}B ({len(router_body)}B)"
                    )
                (rdir / "SKILL.md").write_bytes(router_md_bytes)

                for skill in router_skills:
                    sname = skill["name"]
                    if sname in suite_covered_skills:
                        raise BuildError(f"{pname}: skill {sname} covered by multiple routers")
                    suite_covered_skills.add(sname)

                    rewritten_raw = _rewrite_links_for_suite_reference(
                        skill["raw"].decode("utf-8"), sname
                    ).encode("utf-8")
                    (refs_dir / f"{sname}.md").write_bytes(rewritten_raw)

                    for rel_res, (res_data, res_mode) in sorted(skill["resources"].items()):
                        if rel_res == "agents/openai.yaml":
                            continue
                        if rel_res.startswith("references/"):
                            sub_rel = rel_res[len("references/") :]
                            target = refs_dir / sname / sub_rel
                        else:
                            target = refs_dir / sname / rel_res
                        target.parent.mkdir(parents=True, exist_ok=True)
                        target.write_bytes(res_data)
                        target.chmod(res_mode)

            expected_suite_skills = {s["name"] for s in pack_skills}
            if suite_covered_skills != expected_suite_skills:
                missing_ss = sorted(expected_suite_skills - suite_covered_skills)
                extra_ss = sorted(suite_covered_skills - expected_suite_skills)
                raise BuildError(
                    f"{pname}: suite routers skill mismatch (missing={missing_ss}, extra={extra_ss})"
                )
        else:
            for skill in pack_skills:
                sdir = pack_dir / "skills" / skill["name"]
                sdir.mkdir(parents=True)
                existing_ref_paths = set(skill["resources"].keys())
                new_body, extra_refs = split_oversized_body(
                    skill["name"],
                    skill["display_name"],
                    skill["body_bytes"],
                    existing_ref_paths,
                    max_body,
                )
                if extra_refs:
                    split_skills.append(skill["name"])
                (sdir / "SKILL.md").write_bytes(skill["fm_raw"] + new_body)

                for rel_res, (res_data, res_mode) in sorted(skill["resources"].items()):
                    target = sdir / rel_res
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(res_data)
                    target.chmod(res_mode)
                for rel_extra, extra_data in sorted(extra_refs.items()):
                    target = sdir / rel_extra
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(extra_data)

        (pack_dir / "LICENSE").write_bytes(license_bytes)
        readme_text = render_pack_readme(marketplace, pack, pack_skills, agents_info, split_skills)
        if len(readme_text.split()) < 40:
            raise BuildError(f"{pname}: generated README.md under 40 words")
        expected_install = f"/plugin install {pname} --marketplace {marketplace['github_repo']}"
        if expected_install not in readme_text:
            raise BuildError(f"{pname}: generated README.md missing Claude install command")
        (pack_dir / "README.md").write_text(readme_text, encoding="utf-8")

        root_manifest = {
            "$schema": AGENT_PLUGINS_SCHEMA,
            "name": pname,
            "displayName": pack["displayName"],
            "version": marketplace["version"],
            "description": pack["description"],
            "author": marketplace["owner"],
            "homepage": marketplace["homepage"],
            "repository": marketplace["repository"],
            "license": marketplace["license"],
            "keywords": pack["keywords"],
            "logo": "assets/icon.png",
            "suggestedPrompts": prompts,
        }
        (pack_dir / "plugin.json").write_bytes(json_bytes(root_manifest))

        claude_manifest = {
            "name": pname,
            "displayName": pack["displayName"],
            "version": marketplace["version"],
            "description": pack["description"],
            "author": marketplace["owner"],
            "homepage": marketplace["homepage"],
            "repository": marketplace["repository"],
            "license": marketplace["license"],
            "keywords": pack["keywords"],
            "icon": "./assets/icon.png",
        }
        claude_hooks_rel = pack.get("claude_hooks")
        if claude_hooks_rel:
            hpath = root / claude_hooks_rel
            _assert_not_symlink(hpath)
            if not hpath.is_file():
                raise BuildError(f"Missing claude_hooks file: {hpath}")
            hdata = hpath.read_bytes()
            try:
                hjson = json.loads(hdata.decode("utf-8"))
                if not isinstance(hjson, dict) or not isinstance(hjson.get("hooks"), dict):
                    raise BuildError(f"Invalid hooks schema in {hpath}")
            except (ValueError, UnicodeError) as err:
                raise BuildError(f"Invalid JSON in {hpath}: {err}") from err
            sources[claude_hooks_rel] = digest(hdata)
            (pack_dir / ".claude-plugin/hooks.json").write_bytes(json_bytes(hjson))
            claude_manifest["hooks"] = "./.claude-plugin/hooks.json"
        (pack_dir / ".claude-plugin/plugin.json").write_bytes(json_bytes(claude_manifest))

        codex_manifest = {
            "name": pname,
            "version": marketplace["version"],
            "description": pack["description"],
            "author": marketplace["owner"],
            "homepage": marketplace["homepage"],
            "repository": marketplace["repository"],
            "license": marketplace["license"],
            "keywords": pack["keywords"],
            "skills": "./skills/",
            "interface": {
                "displayName": pack["displayName"],
                "shortDescription": pack["shortDescription"],
                "longDescription": pack["description"],
                "developerName": marketplace["owner"]["name"],
                "category": defaults["category"],
                "capabilities": defaults["codex_capabilities"],
                "websiteURL": marketplace["homepage"],
                "defaultPrompt": prompts,
                "brandColor": pack["brandColor"],
                "composerIcon": "./assets/icon.png",
                "logo": "./assets/icon.png",
            },
        }
        (pack_dir / ".codex-plugin/plugin.json").write_bytes(json_bytes(codex_manifest))

        claude_market_plugins.append({
            "name": pname,
            "description": pack["description"],
            "version": marketplace["version"],
            "author": marketplace["owner"],
            "homepage": marketplace["homepage"],
            "repository": marketplace["repository"],
            "license": marketplace["license"],
            "keywords": pack["keywords"],
            "category": defaults["claude_category"],
            "tags": pack["tags"],
            "source": f"./plugins/{pname}",
        })
        codex_market_plugins.append({
            "name": pname,
            "source": {
                "source": "local",
                "path": f"./plugins/{pname}",
            },
            "policy": defaults["codex_policy"],
            "category": defaults["category"],
            "interface": {
                "displayName": pack["displayName"],
                "shortDescription": pack["shortDescription"],
            },
        })

        pack_summaries[pname] = {
            "kind": pack["kind"],
            "band": pack["band"],
            "skills": len(pack["routers"]) if pack.get("kind") == "suite" else len(pack_skills),
            "referenced_skills": len(pack_skills) if pack.get("kind") == "suite" else 0,
            "auto_skills": len(pack["routers"]) if pack.get("kind") == "suite" else sum(1 for s in pack_skills if not s["disable_model_invocation"]),
            "explicit_only_skills": sum(1 for s in pack_skills if s["disable_model_invocation"]),
            "agents": len(agents_info),
            "split_skills": split_skills,
        }

    if modular_domains != all_domains:
        missing_d = sorted(all_domains - modular_domains)
        raise BuildError(f"Modular packs do not cover all canonical domains; missing: {missing_d}")
    if modular_skills != all_skill_names:
        missing_s = sorted(all_skill_names - modular_skills)
        raise BuildError(f"Modular packs do not cover all canonical skills; missing: {missing_s}")

    (stage_root / ".claude-plugin").mkdir(parents=True)
    (stage_root / ".claude-plugin/marketplace.json").write_bytes(json_bytes({
        "name": marketplace["name"],
        "owner": marketplace["owner"],
        "metadata": {
            "description": marketplace["description"],
            "version": marketplace["version"],
        },
        "plugins": claude_market_plugins,
    }))

    (stage_root / ".agents/plugins").mkdir(parents=True)
    (stage_root / ".agents/plugins/marketplace.json").write_bytes(json_bytes({
        "name": marketplace["name"],
        "interface": {
            "displayName": marketplace["displayName"],
        },
        "plugins": codex_market_plugins,
    }))

    generated_files = collect_generated_hashes(stage_root, stage_plugins)
    receipt = {
        "profile": BUILD_PROFILE,
        "version": marketplace["version"],
        "packs": pack_summaries,
        "source_sha256": digest(json_bytes(dict(sorted(sources.items())))),
        "generated_files": generated_files,
    }
    (stage_plugins / RECEIPT_NAME).write_bytes(json_bytes(receipt))
    return receipt, pack_summaries


def build_plugins(root: Path, check_only: bool = False, force: bool = False) -> dict:
    root = root.resolve()
    if not check_only:
        check_existing_receipt(root, force=force)

    # Always stage in OS temp dir so --check and builds work even when root.parent is read-only.
    with tempfile.TemporaryDirectory(prefix="education-plugin-build-") as tmp:
        stage_root = Path(tmp)
        receipt, _ = stage_build(root, stage_root)

        if check_only:
            actual = collect_generated_hashes(root, root / "plugins")
            expected = receipt["generated_files"]
            if actual != expected:
                missing = sorted(set(expected) - set(actual))
                extra = sorted(set(actual) - set(expected))
                changed = sorted(k for k in set(expected) & set(actual) if expected[k] != actual[k])
                raise BuildError(
                    f"Generated plugins are out of sync with sources "
                    f"(missing={len(missing)}, extra={len(extra)}, changed={len(changed)}). "
                    f"Run: python3 scripts/build-plugins.py"
                )
            receipt_path = root / "plugins" / RECEIPT_NAME
            _assert_not_symlink(receipt_path)
            if not receipt_path.is_file() or receipt_path.read_bytes() != (stage_root / "plugins" / RECEIPT_NAME).read_bytes():
                raise BuildError("plugins/.build-receipt.json is out of sync. Run: python3 scripts/build-plugins.py")
            return receipt

        target_plugins = root / "plugins"
        staged_plugins = stage_root / "plugins"
        claude_mp = root / ".claude-plugin/marketplace.json"
        codex_mp = root / ".agents/plugins/marketplace.json"
        _assert_not_symlink(target_plugins)
        _assert_not_symlink(claude_mp)
        _assert_not_symlink(codex_mp)

        prev_claude = claude_mp.read_bytes() if claude_mp.is_file() else None
        prev_codex = codex_mp.read_bytes() if codex_mp.is_file() else None
        backup: Path | None = None
        if target_plugins.exists():
            backup = Path(tempfile.mkdtemp(prefix=".plugins-backup-", dir=root))
            backup.rmdir()
            target_plugins.rename(backup)
        try:
            shutil.copytree(staged_plugins, target_plugins)
            claude_mp.parent.mkdir(parents=True, exist_ok=True)
            claude_mp.write_bytes((stage_root / ".claude-plugin/marketplace.json").read_bytes())
            codex_mp.parent.mkdir(parents=True, exist_ok=True)
            codex_mp.write_bytes((stage_root / ".agents/plugins/marketplace.json").read_bytes())
            if backup and backup.exists():
                shutil.rmtree(backup)
        except Exception:
            if target_plugins.exists():
                shutil.rmtree(target_plugins)
            if backup and backup.exists():
                backup.rename(target_plugins)
            if prev_claude is not None:
                claude_mp.write_bytes(prev_claude)
            elif claude_mp.exists():
                claude_mp.unlink()
            if prev_codex is not None:
                codex_mp.write_bytes(prev_codex)
            elif codex_mp.exists():
                codex_mp.unlink()
            raise
        return receipt


def build_release_zips(root: Path, tag: str, output_dir: Path | None = None) -> dict:
    """Create deterministic ZIP archives + Antigravity marketplace.json in dist/releases/."""
    root = root.resolve()
    catalog = json.loads((root / "plugin-catalog.json").read_text(encoding="utf-8"))
    marketplace = catalog["marketplace"]
    gh_repo = marketplace["github_repo"]
    out = (output_dir or (root / "dist/releases")).resolve()
    out.mkdir(parents=True, exist_ok=True)

    checksums = []
    agy_entries = []
    for pack in catalog["packs"]:
        pname = pack["name"]
        pdir = root / "plugins" / pname
        if not pdir.is_dir():
            raise BuildError(f"Missing built plugin directory: {pdir}. Run build-plugins.py first.")
        zip_name = f"{pname}-{tag}.zip"
        zip_path = out / zip_name
        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
            for fpath in regular_files(pdir):
                rel = str(fpath.relative_to(pdir)).replace("\\", "/")
                info = zipfile.ZipInfo(rel, date_time=ZIP_FIXED_DT)
                mode = fpath.stat().st_mode & 0o777
                info.external_attr = (0o100000 | mode) << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                zf.writestr(info, fpath.read_bytes())
        zip_sha = digest(zip_path.read_bytes())
        checksums.append(f"{zip_sha}  {zip_name}")
        agy_entries.append({
            "name": pname,
            "version": marketplace["version"],
            "description": pack["description"],
            "source": {
                "url": f"https://github.com/{gh_repo}/releases/download/{tag}/{zip_name}",
                "sha256": zip_sha,
            },
        })

    agy_catalog = {
        "name": marketplace["name"],
        "plugins": agy_entries,
    }
    agy_path = out / "antigravity-marketplace.json"
    agy_path.write_bytes(json_bytes(agy_catalog))
    checksums.append(f"{digest(agy_path.read_bytes())}  antigravity-marketplace.json")
    (out / "SHA256SUMS.txt").write_text("\n".join(checksums) + "\n", encoding="utf-8")
    return {"output": str(out), "archives": len(agy_entries), "tag": tag}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--check", action="store_true", help="Verify generated outputs match sources byte-for-byte")
    parser.add_argument("--force", action="store_true", help="Rebuild even if plugins/ has local edits")
    parser.add_argument("--dist-releases", action="store_true", help="Also build deterministic ZIPs + Antigravity marketplace.json in dist/releases/")
    parser.add_argument("--tag", type=str, help="Release tag (e.g. v3.2.0) for --dist-releases")
    args = parser.parse_args()

    try:
        receipt = build_plugins(args.root, check_only=args.check, force=args.force)
        mode = "Verified" if args.check else "Built"
        print(
            f"{mode} {len(receipt['packs'])} plugins (v{receipt['version']}); "
            f"source SHA-256 {receipt['source_sha256'][:16]}..."
        )
        if args.dist_releases:
            tag = args.tag or f"v{receipt['version']}"
            rel_info = build_release_zips(args.root, tag=tag)
            print(f"Packaged {rel_info['archives']} release archives + antigravity-marketplace.json in {rel_info['output']}")
    except (BuildError, OSError) as err:
        parser.exit(1, f"Plugin build failed: {err}\n")


if __name__ == "__main__":
    main()
