"""Multi-platform plugin build, parity, schema, icon, link, and safety tests."""
from __future__ import annotations

import hashlib
import importlib.util
import itertools
import json
import re
import shutil
import struct
import tempfile
import unittest
import zipfile
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("build_plugins", ROOT / "scripts/build-plugins.py")
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


class TrackedPluginsIntegrity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = json.loads((ROOT / "plugin-catalog.json").read_text(encoding="utf-8"))
        cls.marketplace = cls.catalog["marketplace"]
        cls.packs = cls.catalog["packs"]

    def test_check_mode_matches_tracked_outputs_byte_for_byte(self):
        receipt = builder.build_plugins(ROOT, check_only=True)
        self.assertEqual(receipt["version"], self.marketplace["version"])
        self.assertEqual(len(receipt["packs"]), len(self.packs))

    def test_modular_packs_form_strict_disjoint_partition_of_all_165_skills(self):
        canonical_skills = {p.parent.name for p in ROOT.glob("skills/*/*/SKILL.md")}
        self.assertEqual(len(canonical_skills), 165)

        seen = set()
        for pack in self.packs:
            if pack["kind"] != "modular":
                continue
            pdir = ROOT / "plugins" / pack["name"] / "skills"
            pack_skills = {p.parent.name for p in pdir.glob("*/SKILL.md")}
            self.assertEqual(seen & pack_skills, set(), f"Overlap in {pack['name']}")
            seen |= pack_skills
        self.assertEqual(seen, canonical_skills)

    def test_archive_bundle_contains_all_165_skills_and_12_codex_sidecars(self):
        archive_skills = sorted((ROOT / "plugins/education-agent-skills/skills").glob("*/SKILL.md"))
        self.assertEqual(len(archive_skills), 165)
        sidecars = sorted((ROOT / "plugins/education-agent-skills/skills").glob("*/agents/openai.yaml"))
        self.assertEqual(len(sidecars), 12)
        for sc in sidecars:
            self.assertEqual(
                yaml.safe_load(sc.read_text(encoding="utf-8")),
                {"policy": {"allow_implicit_invocation": False}},
            )

    def test_master_educator_suite_has_8_routers_152_refs_4_agents_and_zero_student_leakage(self):
        suite_dir = ROOT / "plugins/educator-toolkit"
        routers = sorted((suite_dir / "skills").glob("*/SKILL.md"))
        self.assertEqual(len(routers), 8)

        referenced = sorted((suite_dir / "skills").glob("*/references/*.md"))
        self.assertEqual(len(referenced), 152)
        ref_names = {p.stem for p in referenced}
        self.assertEqual(len(ref_names), 152)

        canonical_educator = {
            p.parent.name
            for p in ROOT.glob("skills/*/*/SKILL.md")
            if p.parent.parent.name != "student-learning"
        }
        canonical_student = {p.parent.name for p in ROOT.glob("skills/student-learning/*/SKILL.md")}
        self.assertEqual(ref_names, canonical_educator)
        self.assertEqual(ref_names & canonical_student, set())

        agents = sorted((suite_dir / "agents").glob("*.md"))
        self.assertEqual(
            [a.stem for a in agents],
            [
                "curriculum-panel-reviewer",
                "inclusion-access-partner",
                "pathway-orchestrator",
                "unit-architect",
            ],
        )

        # Verify compact system-prompt footprint across all 8 routers (< 2,500 chars total)
        desc_chars = 0
        for rmd in routers:
            meta, _, _, _ = builder.read_markdown_frontmatter(rmd)
            desc_chars += len(f"- educator-toolkit:{meta['name']}: {meta['description']}\n")
        self.assertLessEqual(desc_chars, 2500)

    def test_student_pack_is_isolated_and_visually_inverted(self):
        student = next(p for p in self.packs if p["name"] == "edu-student")
        self.assertEqual(student["domains"], ["student-learning"])
        self.assertEqual(student["band"], "student")
        self.assertTrue(student.get("isolated"))
        self.assertEqual(student["rules"], ["plugin-src/rules/edu-student.md"])
        svg = (ROOT / "plugins/edu-student/assets/icon.svg").read_text(encoding="utf-8")
        self.assertIn("#F5F0E4", svg)
        self.assertIn("stroke=", svg)
        # Ensure edu-student SVG border geometry matches PNG (x=43.0 for outer=32, width=22)
        self.assertIn('x="43.0"', svg)

    def test_all_packs_satisfy_cross_platform_manifest_icon_readme_and_size_rules(self):
        max_body = self.catalog["defaults"]["max_skill_body_bytes"]
        max_rules = self.catalog["defaults"]["max_rules_bytes"]
        expected_version = self.marketplace["version"]
        gh_repo = self.marketplace["github_repo"]

        self.assertFalse((ROOT / ".claude-plugin/plugin.json").exists())
        self.assertFalse((ROOT / ".codex-plugin/plugin.json").exists())

        for pack in self.packs:
            pname = pack["name"]
            pdir = ROOT / "plugins" / pname

            root_m = json.loads((pdir / "plugin.json").read_text(encoding="utf-8"))
            self.assertEqual(root_m["$schema"], builder.AGENT_PLUGINS_SCHEMA)
            self.assertEqual(root_m["name"], pname)
            self.assertEqual(root_m["version"], expected_version)
            self.assertEqual(root_m["logo"], "assets/icon.png")
            self.assertEqual(len(root_m["suggestedPrompts"]), 3)
            self.assertNotIn("skills", root_m)

            claude_m = json.loads((pdir / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
            self.assertEqual(claude_m["name"], pname)
            self.assertEqual(claude_m["displayName"], pack["displayName"])
            self.assertNotIn("display_name", claude_m)
            self.assertEqual(claude_m["version"], expected_version)
            self.assertEqual(claude_m["license"], "CC-BY-SA-4.0")
            self.assertEqual(claude_m["icon"], "./assets/icon.png")

            codex_m = json.loads((pdir / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
            self.assertEqual(codex_m["name"], pname)
            self.assertEqual(codex_m["version"], expected_version)
            self.assertEqual(codex_m["skills"], "./skills/")
            self.assertEqual(codex_m["interface"]["defaultPrompt"], pack["suggestedPrompts"])

            png_data = (pdir / "assets/icon.png").read_bytes()
            self.assertLess(len(png_data), 2 * 1024 * 1024)
            w, h = struct.unpack(">II", png_data[16:24])
            self.assertEqual(w, h)
            self.assertTrue(512 <= w <= 2048)

            readme = (pdir / "README.md").read_text(encoding="utf-8")
            self.assertGreaterEqual(len(readme.split()), 40)
            self.assertIn(f"/plugin install {pname} --marketplace {gh_repo}", readme)
            self.assertIn("Claude Desktop & CoWork", readme)
            self.assertIn("## What's Inside", readme)
            self.assertEqual((pdir / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes())

            rules_file = pdir / "rules/AGENTS.md"
            self.assertTrue(rules_file.is_file())
            rules_bytes = rules_file.read_bytes()
            self.assertFalse(rules_bytes.startswith(b"---"))
            self.assertLessEqual(len(rules_bytes), max_rules)

            for smd in (pdir / "skills").glob("*/SKILL.md"):
                _, _, body, _ = builder.read_markdown_frontmatter(smd)
                self.assertLessEqual(len(body), max_body, f"{smd} exceeds {max_body}B")

            self.assertFalse(any(p.is_symlink() for p in pdir.rglob("*")))

    def test_lossless_multiset_splitting_known_limitations_and_extended_guides(self):
        for canonical in sorted(ROOT.glob("skills/*/*/SKILL.md")):
            _, _, orig_body, _ = builder.read_markdown_frontmatter(canonical)
            orig_text = orig_body.decode("utf-8")
            sname = canonical.parent.name
            gen_dir = ROOT / "plugins/education-agent-skills/skills" / sname
            _, _, gen_body, _ = builder.read_markdown_frontmatter(gen_dir / "SKILL.md")
            gen_text = gen_body.decode("utf-8")

            # Every skill with a canonical Known Limitations heading keeps it inline in SKILL.md
            if re.search(r"^#{1,3} +Known Limitations\s*$", orig_text, re.M):
                self.assertRegex(
                    gen_text,
                    r"(?m)^#{1,3} +Known Limitations\s*$",
                    f"{sname}: Known Limitations was swallowed out of SKILL.md",
                )

            # Multiset line check (catches dropped duplicate lines too)
            orig_counts = Counter(builder._normalize_lines_for_lossless(orig_text))
            combined_counts = Counter(builder._normalize_lines_for_lossless(gen_text))
            if (gen_dir / "references").is_dir():
                for ref in (gen_dir / "references").rglob("*.md"):
                    ref_text = ref.read_text(encoding="utf-8")
                    combined_counts.update(builder._normalize_lines_for_lossless(ref_text))
                    if ref.name == "extended-guide.md":
                        self.assertTrue(
                            ref_text.lstrip().startswith("#"),
                            f"{sname}/references/extended-guide.md must begin with a markdown heading",
                        )
            missing = [ln for ln, cnt in orig_counts.items() if combined_counts[ln] < cnt]
            self.assertEqual(missing, [], f"Lost prose in {sname}: {missing[:3]}")

        # Verify panel-review keeps its 7-role core prompt inline and splits at ARTEFACT-SPECIFIC DIMENSIONS
        pr_md = (ROOT / "plugins/edu-leadership/skills/panel-review/SKILL.md").read_text(encoding="utf-8")
        pr_ext = (ROOT / "plugins/edu-leadership/skills/panel-review/references/extended-guide.md").read_text(encoding="utf-8")
        self.assertIn("ROLE 1", pr_md)
        self.assertIn("## ARTEFACT-SPECIFIC DIMENSIONS", pr_ext)
        self.assertIn("# Known Limitations", pr_md)

    def test_all_relative_markdown_links_resolve_across_all_generated_plugins(self):
        link_re = re.compile(r"\]\(([^)\s#]+)(?:#[^)\s]*)?\)")
        for md_file in sorted((ROOT / "plugins").rglob("*.md")):
            text = md_file.read_text(encoding="utf-8")
            # Strip fenced code blocks before scanning links
            cleaned_lines = []
            in_fence = False
            fc, fl = "", 0
            for ln in text.splitlines():
                st = ln.lstrip()
                fm = re.match(r"^(`{3,}|~{3,})", st)
                if fm:
                    tok = fm.group(1)
                    if not in_fence:
                        in_fence, fc, fl = True, tok[0], len(tok)
                    elif tok[0] == fc and len(tok) >= fl and st[len(tok) :].strip() == "":
                        in_fence = False
                    continue
                if not in_fence:
                    cleaned_lines.append(ln)
            for target in link_re.findall("\n".join(cleaned_lines)):
                if re.match(r"^(?:https?://|mailto:|#)", target):
                    continue
                resolved = (md_file.parent / target).resolve()
                self.assertTrue(
                    resolved.exists(),
                    f"Broken relative markdown link in {md_file.relative_to(ROOT)}: ({target})",
                )

    def test_marketplaces_list_suite_first_and_archive_last(self):
        claude_mp = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
        codex_mp = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text(encoding="utf-8"))
        c_names = [p["name"] for p in claude_mp["plugins"]]
        x_names = [p["name"] for p in codex_mp["plugins"]]
        self.assertEqual(c_names, x_names)
        self.assertEqual(c_names[0], "educator-toolkit")
        self.assertEqual(c_names[1], "edu-core")
        self.assertEqual(c_names[-1], "education-agent-skills")
        self.assertEqual(claude_mp["metadata"]["version"], self.marketplace["version"])
        for entry in claude_mp["plugins"]:
            self.assertEqual(entry["version"], self.marketplace["version"])
            self.assertTrue((ROOT / entry["source"]).is_dir())
        for entry in codex_mp["plugins"]:
            self.assertTrue((ROOT / entry["source"]["path"]).is_dir())

    def test_claude_hooks_present_for_suite_and_student_only(self):
        for pname in ("educator-toolkit", "edu-student"):
            pdir = ROOT / "plugins" / pname
            cm = json.loads((pdir / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
            self.assertEqual(cm.get("hooks"), "./.claude-plugin/hooks.json")
            hfile = pdir / ".claude-plugin/hooks.json"
            self.assertTrue(hfile.is_file())
            hdata = json.loads(hfile.read_text(encoding="utf-8"))
            self.assertIn("UserPromptSubmit", hdata.get("hooks", {}))

    def test_claude_code_core_plus_any_two_teacher_packs_under_16k_chars(self):
        reg = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))
        by_d = {}
        for s in reg["skills"]:
            by_d.setdefault(s["domain"], []).append(s)

        chars = {}
        for p in self.packs:
            if p["kind"] != "modular" or p["band"] != "educator":
                continue
            items = [s for d in p["domains"] for s in by_d[d] if not s["disable_model_invocation"]]
            chars[p["name"]] = sum(len(f"- {p['name']}:{s['name']}: {s['description']}\n") for s in items)

        specialties = [k for k in chars if k != "edu-core"]
        for a, b in itertools.combinations(specialties, 2):
            total = chars["edu-core"] + chars[a] + chars[b]
            self.assertLessEqual(
                total, 16000, f"edu-core + {a} + {b} exceeded 16k CC cap: {total} chars"
            )

    def test_release_zip_determinism_and_antigravity_marketplace_schema(self):
        with tempfile.TemporaryDirectory() as t1, tempfile.TemporaryDirectory() as t2:
            builder.build_release_zips(ROOT, tag="v3.2.0", output_dir=Path(t1))
            builder.build_release_zips(ROOT, tag="v3.2.0", output_dir=Path(t2))
            mp1 = json.loads((Path(t1) / "antigravity-marketplace.json").read_text(encoding="utf-8"))
            mp2 = json.loads((Path(t2) / "antigravity-marketplace.json").read_text(encoding="utf-8"))
            self.assertEqual(mp1, mp2)
            self.assertEqual(len(mp1["plugins"]), len(self.packs))
            for entry in mp1["plugins"]:
                self.assertEqual(entry["version"], self.marketplace["version"])
                self.assertTrue(entry["source"]["url"].startswith("https://"))
                zname = entry["source"]["url"].rsplit("/", 1)[-1]
                zpath = Path(t1) / zname
                self.assertEqual(hashlib.sha256(zpath.read_bytes()).hexdigest(), entry["source"]["sha256"])
                with zipfile.ZipFile(zpath) as zf:
                    names = set(zf.namelist())
                    self.assertIn("plugin.json", names)
                    self.assertIn(".claude-plugin/plugin.json", names)
                    self.assertIn(".codex-plugin/plugin.json", names)
                    self.assertNotIn(builder.RECEIPT_NAME, names)


class BuilderSafetyFixtures(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "repo"
        self.root.mkdir()
        (self.root / "LICENSE").write_text("CC-BY-SA-4.0 fixture\n", encoding="utf-8")
        (self.root / "plugin-src/rules").mkdir(parents=True)
        (self.root / "plugin-src/rules/base.md").write_text("# Rules\n\nKeep evidence honest.\n", encoding="utf-8")
        (self.root / "plugin-src/icons").mkdir(parents=True)
        shutil.copyfile(ROOT / "plugin-src/icons/edu-core.png", self.root / "plugin-src/icons/pack.png")
        shutil.copyfile(ROOT / "plugin-src/icons/edu-core.svg", self.root / "plugin-src/icons/pack.svg")
        sdir = self.root / "skills/demo/sample-skill"
        sdir.mkdir(parents=True)
        (sdir / "SKILL.md").write_text(
            "---\nname: sample-skill\nskill_name: Sample Skill\ndescription: Demo skill description\n"
            "skill_id: demo/sample-skill\nevidence_strength: strong\ndisable-model-invocation: false\n---\n\n"
            "# Demo\n\nBody text.\n",
            encoding="utf-8",
        )
        (self.root / "plugin-catalog.json").write_text(json.dumps({
            "schema_version": 1,
            "marketplace": {
                "name": "demo-market",
                "displayName": "Demo Market",
                "version": "1.0.0",
                "description": "Demo marketplace for fixture tests.",
                "owner": {"name": "Tester", "url": "https://example.com"},
                "homepage": "https://example.com/repo",
                "repository": "https://example.com/repo",
                "license": "CC-BY-SA-4.0",
                "github_repo": "owner/repo",
            },
            "defaults": {
                "category": "Education",
                "claude_category": "education",
                "codex_capabilities": ["Interactive"],
                "codex_policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                "max_skill_body_bytes": 24000,
                "max_rules_bytes": 2000,
            },
            "packs": [{
                "name": "demo-pack",
                "kind": "modular",
                "band": "educator",
                "displayName": "Demo Pack",
                "shortDescription": "Demo pack short description",
                "description": "A demo pack used to verify build safety and receipt invariants.",
                "domains": ["demo"],
                "icon_png": "plugin-src/icons/pack.png",
                "icon_svg": "plugin-src/icons/pack.svg",
                "brandColor": "#1D4E56",
                "keywords": ["education"],
                "tags": ["education"],
                "suggestedPrompts": ["Prompt one", "Prompt two", "Prompt three"],
                "rules": ["plugin-src/rules/base.md"],
                "agents": [],
                "audience": "Test educators",
            }],
        }), encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_repeat_builds_leave_zero_stray_files_in_repo_root(self):
        builder.build_plugins(self.root)
        first_entries = sorted(p.name for p in self.root.iterdir())
        builder.build_plugins(self.root)
        builder.build_plugins(self.root, force=True)
        second_entries = sorted(p.name for p in self.root.iterdir())
        self.assertEqual(first_entries, second_entries)
        self.assertFalse(any(name.startswith(("tmp", ".plugins-backup")) for name in second_entries))

    def test_refuses_to_overwrite_hand_edited_plugins_without_force(self):
        builder.build_plugins(self.root)
        target = self.root / "plugins/demo-pack/README.md"
        target.write_text("custom local edit\n", encoding="utf-8")
        with self.assertRaisesRegex(builder.BuildError, "modified"):
            builder.build_plugins(self.root)
        self.assertEqual(target.read_text(encoding="utf-8"), "custom local edit\n")
        builder.build_plugins(self.root, force=True)
        builder.build_plugins(self.root, check_only=True)

    def test_rejects_symlink_in_canonical_skills_and_generated_outputs(self):
        link = self.root / "skills/demo/linked-skill"
        link.symlink_to(self.root / "skills/demo/sample-skill", target_is_directory=True)
        with self.assertRaisesRegex(builder.BuildError, "Symlink"):
            builder.build_plugins(self.root)
        link.unlink()

        builder.build_plugins(self.root)
        mp = self.root / ".claude-plugin/marketplace.json"
        real_copy = self.root / "external.json"
        shutil.copyfile(mp, real_copy)
        mp.unlink()
        mp.symlink_to(real_copy)
        with self.assertRaisesRegex(builder.BuildError, "symlink"):
            builder.build_plugins(self.root, check_only=True)
        with self.assertRaisesRegex(builder.BuildError, "symlink"):
            builder.build_plugins(self.root, force=True)


if __name__ == "__main__":
    unittest.main()
