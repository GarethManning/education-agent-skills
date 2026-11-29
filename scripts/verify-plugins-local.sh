#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

TAG="${1:-v$(python3 -c "import json; print(json.load(open('plugin-catalog.json'))['marketplace']['version'])")}"

echo "==> 0. Verifying canonical skills/ directory is untouched"
git diff --quiet skills/ || { echo "ERROR: canonical skills/ has local edits"; exit 1; }
echo "  [skills immutability] OK"

echo "==> 1. Checking deterministic plugin build parity"
python3 scripts/build-plugins.py --check

echo "==> 2. Building deterministic release ZIPs ($TAG)"
python3 scripts/build-plugins.py --dist-releases --tag "$TAG"

echo "==> 3. Running Python unit & safety test suites"
python3 -m unittest discover -s tests -p "test_*.py" -v

echo "==> 4. Validating all plugins + ZIPs + release marketplace with Antigravity (agy --strict)"
for d in plugins/*/; do
  name="$(basename "$d")"
  agy plugin validate "$d" --strict --json > /dev/null
  echo "  [agy dir]  OK: $name"
done
for z in dist/releases/*.zip; do
  agy plugin validate "$z" --strict --json > /dev/null
  echo "  [agy zip]  OK: $(basename "$z")"
done
# Validate Antigravity release marketplace schema (pre-publish URLs may 404 until tagged,
# so assert top-level findings == [] and all catalog entries parsed with zero version/schema skips).
EXPECTED_PACKS=$(python3 -c "import json; print(len(json.load(open('plugin-catalog.json'))['packs']))")
(agy plugin validate dist/releases/antigravity-marketplace.json --json || true) | python3 -c "
import json, sys
expected = int(sys.argv[1])
r = json.load(sys.stdin)
assert r.get('findings') == [], f'Marketplace schema findings: {r.get(\"findings\")}'
plugins = r.get('plugins', [])
assert len(plugins) == expected, f'Expected {expected} plugins in antigravity-marketplace.json, got {len(plugins)}'
print(f'  [agy marketplace schema] OK: 0 top-level findings, {len(plugins)}/{expected} entries parsed')
" "$EXPECTED_PACKS"

echo "==> 5. Validating marketplace + all plugins with Claude Directory (--profile directory --strict)"
claude plugin validate . --strict --json > /dev/null
echo "  [claude marketplace] OK"
for d in plugins/*/; do
  name="$(basename "$d")"
  claude plugin validate "$d" --profile directory --strict --json > /dev/null
  echo "  [claude directory]   OK: $name"
done

echo "==> 6. Testing isolated OpenAI Codex marketplace registration & installation"
TMP_CODEX="$(mktemp -d)"
trap 'rm -rf "$TMP_CODEX"' EXIT
CODEX_HOME="$TMP_CODEX" codex plugin marketplace add "$ROOT" > /dev/null
PACKS=$(python3 -c "import json; print(' '.join(p['name'] for p in json.load(open('plugin-catalog.json'))['packs']))")
for p in $PACKS; do
  CODEX_HOME="$TMP_CODEX" codex plugin add "${p}@education-agent-skills" > /dev/null
  echo "  [codex add] OK: ${p}@education-agent-skills"
done
CODEX_HOME="$TMP_CODEX" codex plugin list --marketplace education-agent-skills --json | python3 -c "
import json, pathlib, sys
data = json.load(sys.stdin)
expected = int(sys.argv[2])
installed = data.get('installed', [])
assert len(installed) == expected, f'Expected {expected} installed plugins in codex listing, got {len(installed)}'
for p in installed:
    assert p.get('installed') is True, f'Not installed: {p}'
    assert p.get('enabled') is True, f'Not enabled: {p}'
cache_root = pathlib.Path(sys.argv[1]) / 'plugins' / 'cache'
archive_skills = list((cache_root / 'education-agent-skills' / 'education-agent-skills').rglob('SKILL.md'))
archive_sidecars = list((cache_root / 'education-agent-skills' / 'education-agent-skills').rglob('agents/openai.yaml'))
suite_routers = list((cache_root / 'education-agent-skills' / 'educator-toolkit').glob('*/skills/*/SKILL.md'))
suite_refs = list((cache_root / 'education-agent-skills' / 'educator-toolkit').glob('*/skills/*/references/*.md'))
assert len(archive_skills) == 165, f'Expected 165 cached archive skills, got {len(archive_skills)}'
assert len(archive_sidecars) == 12, f'Expected 12 cached archive openai.yaml sidecars, got {len(archive_sidecars)}'
assert len(suite_routers) == 8, f'Expected 8 cached suite routers, got {len(suite_routers)}'
assert len(suite_refs) == 152, f'Expected 152 cached suite skill references, got {len(suite_refs)}'
print(f'  [codex list] OK: all {len(installed)}/{expected} plugins installed & enabled ({len(archive_skills)} archive skills, {len(archive_sidecars)} sidecars, {len(suite_routers)} suite routers -> {len(suite_refs)} refs cached)')
" "$TMP_CODEX" "$EXPECTED_PACKS"

echo "==> All local multi-platform checks passed!"
