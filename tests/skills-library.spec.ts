import { test, expect } from "@playwright/test";
import * as fs from "fs";
import * as path from "path";
import * as yaml from "yaml";

const SKILLS_DIR = path.join(__dirname, "..", "skills");
const REGISTRY_PATH = path.join(__dirname, "..", "registry.json");
const CATALOG_PATH = path.join(__dirname, "..", "plugin-catalog.json");
const CLAUDE_MARKETPLACE_PATH = path.join(__dirname, "..", ".claude-plugin", "marketplace.json");
const CODEX_MARKETPLACE_PATH = path.join(__dirname, "..", ".agents", "plugins", "marketplace.json");
const PLUGINS_DIR = path.join(__dirname, "..", "plugins");
const BUNDLED_SKILLS_PATH = path.join(__dirname, "..", "mcp-server", "src", "skills.json");

// Helper: collect all SKILL.md paths
function getAllSkillPaths(): string[] {
  const paths: string[] = [];
  const domains = fs.readdirSync(SKILLS_DIR);
  for (const domain of domains) {
    const domainPath = path.join(SKILLS_DIR, domain);
    if (!fs.statSync(domainPath).isDirectory()) continue;
    const skills = fs.readdirSync(domainPath);
    for (const skill of skills) {
      const skillFile = path.join(domainPath, skill, "SKILL.md");
      if (fs.existsSync(skillFile)) {
        paths.push(skillFile);
      }
    }
  }
  return paths.sort();
}

// Helper: parse YAML frontmatter from a SKILL.md file
function parseFrontmatter(filePath: string): Record<string, unknown> {
  const content = fs.readFileSync(filePath, "utf-8");
  if (!content.startsWith("---")) throw new Error(`No frontmatter: ${filePath}`);
  const endIdx = content.indexOf("---", 3);
  if (endIdx === -1) throw new Error(`No closing ---: ${filePath}`);
  const fmText = content.slice(3, endIdx);
  return yaml.parse(fmText) as Record<string, unknown>;
}

test.describe("Skill Discovery", () => {
  test("finds the complete published set of 165 SKILL.md files", () => {
    const paths = getAllSkillPaths();
    expect(paths).toHaveLength(165);
  });

  test("skills span the complete set of 20 domains", () => {
    const domains = fs.readdirSync(SKILLS_DIR).filter((d) =>
      fs.statSync(path.join(SKILLS_DIR, d)).isDirectory()
    );
    expect(domains).toHaveLength(20);
  });

  test("every SKILL.md has valid YAML frontmatter", () => {
    const paths = getAllSkillPaths();
    for (const p of paths) {
      expect(() => parseFrontmatter(p)).not.toThrow();
    }
  });

  test("every source SKILL.md has the required name field", () => {
    const paths = getAllSkillPaths();
    for (const p of paths) {
      const fm = parseFrontmatter(p);
      expect(fm.name).toBeTruthy();
      expect(typeof fm.name).toBe("string");
      expect((fm.name as string).length).toBeLessThanOrEqual(64);
      expect(fm.name).toMatch(/^[a-z0-9-]+$/);
    }
  });

  test("every SKILL.md has description <= 250 chars", () => {
    const paths = getAllSkillPaths();
    for (const p of paths) {
      const fm = parseFrontmatter(p);
      expect(fm.description).toBeTruthy();
      expect(typeof fm.description).toBe("string");
      expect((fm.description as string).length).toBeLessThanOrEqual(250);
    }
  });

  test("every SKILL.md has disable-model-invocation boolean", () => {
    const paths = getAllSkillPaths();
    for (const p of paths) {
      const fm = parseFrontmatter(p);
      expect(typeof fm["disable-model-invocation"]).toBe("boolean");
    }
  });

  test("every SKILL.md preserves existing required fields", () => {
    const paths = getAllSkillPaths();
    const requiredFields = ["skill_id", "skill_name", "domain", "evidence_strength"];
    for (const p of paths) {
      const fm = parseFrontmatter(p);
      for (const field of requiredFields) {
        expect(fm[field]).toBeTruthy();
      }
    }
  });
});

test.describe("Registry Validation", () => {
  let registry: {
    version: string;
    standard: string;
    total_skills: number;
    domains: Array<{ id: string; label: string; skill_count: number }>;
    skills: Array<{
      id: string;
      name: string;
      description: string;
      disable_model_invocation: boolean;
      path: string;
      domain: string;
      chain_edges: {
        receives_from: unknown[];
        feeds_into: unknown[];
        output_field: unknown;
        input_field: unknown;
      };
    }>;
  };

  test.beforeAll(() => {
    const content = fs.readFileSync(REGISTRY_PATH, "utf-8");
    registry = JSON.parse(content);
  });

  test("registry.json is valid JSON with correct version", () => {
    expect(registry.version).toBe("2.0");
    expect(registry.standard).toBe("agent-skills-1.0");
  });

  test("registry skill count matches the generated skill list", () => {
    expect(registry.total_skills).toBe(registry.skills.length);
  });

  test("registry domain count matches the generated domain list", () => {
    const uniqueDomains = new Set(registry.skills.map((s) => s.domain));
    expect(registry.domains.length).toBe(uniqueDomains.size);
  });

  test("all descriptions are <= 250 characters", () => {
    for (const s of registry.skills) {
      expect(s.description.length).toBeLessThanOrEqual(250);
    }
  });

  test("all paths start with skills/ and point to existing files", () => {
    for (const s of registry.skills) {
      expect(s.path).toMatch(/^skills\//);
      const fullPath = path.join(__dirname, "..", s.path);
      expect(fs.existsSync(fullPath)).toBe(true);
    }
  });

  test("disable_model_invocation is boolean for all skills", () => {
    for (const s of registry.skills) {
      expect(typeof s.disable_model_invocation).toBe("boolean");
    }
  });

  test("chain_edges fields are null placeholders in v2", () => {
    for (const s of registry.skills) {
      expect(s.chain_edges.output_field).toBeNull();
      expect(s.chain_edges.input_field).toBeNull();
    }
  });

  test("domain skill counts match actual skill entries", () => {
    const counts: Record<string, number> = {};
    for (const s of registry.skills) {
      counts[s.domain] = (counts[s.domain] || 0) + 1;
    }
    for (const d of registry.domains) {
      expect(counts[d.id]).toBe(d.skill_count);
    }
  });

  test("registry matches SKILL.md files on disk", () => {
    const diskPaths = getAllSkillPaths().map((p) =>
      path.relative(path.join(__dirname, ".."), p)
    );
    const registryPaths = registry.skills.map((s) => s.path);
    expect(registryPaths.sort()).toEqual(diskPaths.sort());
  });
});

test.describe("Bundled MCP invariants", () => {
  test("keeps all 165 skills with non-empty prompts and the declared invocation flags", () => {
    const bundled = JSON.parse(fs.readFileSync(BUNDLED_SKILLS_PATH, "utf-8")) as Array<{
      prompt?: unknown;
      metadata?: { "disable-model-invocation"?: unknown };
    }>;

    expect(bundled).toHaveLength(165);
    expect(bundled.every((skill) => typeof skill.prompt === "string" && skill.prompt.trim().length > 0)).toBe(true);
    expect(bundled.filter((skill) => skill.metadata?.["disable-model-invocation"] === true)).toHaveLength(12);
  });
});

test.describe("Plugin Manifest Validation", () => {
  let catalog: {
    marketplace: { name: string; version: string; license: string };
    packs: Array<{ name: string; kind: string; domains: string[]; displayName: string }>;
  };

  test.beforeAll(() => {
    catalog = JSON.parse(fs.readFileSync(CATALOG_PATH, "utf-8"));
  });

  test("root marketplaces stay in lockstep with plugin-catalog.json", () => {
    const claudeMp = JSON.parse(fs.readFileSync(CLAUDE_MARKETPLACE_PATH, "utf-8"));
    const codexMp = JSON.parse(fs.readFileSync(CODEX_MARKETPLACE_PATH, "utf-8"));
    const expectedNames = catalog.packs.map((p) => p.name);

    expect(claudeMp.name).toBe(catalog.marketplace.name);
    expect(codexMp.name).toBe(catalog.marketplace.name);
    expect(claudeMp.metadata.version).toBe(catalog.marketplace.version);
    expect(claudeMp.plugins.map((p: { name: string }) => p.name)).toEqual(expectedNames);
    expect(codexMp.plugins.map((p: { name: string }) => p.name)).toEqual(expectedNames);
    expect(expectedNames[0]).toBe("educator-toolkit");
    expect(expectedNames[1]).toBe("edu-core");
    expect(expectedNames[expectedNames.length - 1]).toBe("education-agent-skills");
    expect(fs.existsSync(path.join(__dirname, "..", ".claude-plugin", "plugin.json"))).toBe(false);
    expect(fs.existsSync(path.join(__dirname, "..", ".codex-plugin", "plugin.json"))).toBe(false);
  });

  test("modular plugins partition all 165 skills with flat discovery across all 4 platforms", () => {
    const seen = new Set<string>();
    const canonicalCount = getAllSkillPaths().length;

    for (const pack of catalog.packs) {
      const packDir = path.join(PLUGINS_DIR, pack.name);
      const agy = JSON.parse(fs.readFileSync(path.join(packDir, "plugin.json"), "utf-8"));
      const claude = JSON.parse(fs.readFileSync(path.join(packDir, ".claude-plugin", "plugin.json"), "utf-8"));
      const codex = JSON.parse(fs.readFileSync(path.join(packDir, ".codex-plugin", "plugin.json"), "utf-8"));

      expect(agy.name).toBe(pack.name);
      expect(claude.name).toBe(pack.name);
      expect(codex.name).toBe(pack.name);
      expect(agy.version).toBe(catalog.marketplace.version);
      expect(claude.version).toBe(catalog.marketplace.version);
      expect(codex.version).toBe(catalog.marketplace.version);
      expect(claude.displayName).toBe(pack.displayName);
      expect(claude.license).toBe("CC-BY-SA-4.0");
      expect(codex.skills).toBe("./skills/");
      expect(fs.existsSync(path.join(packDir, "assets", "icon.png"))).toBe(true);

      const packSkills = fs
        .readdirSync(path.join(packDir, "skills"))
        .filter((s) => fs.existsSync(path.join(packDir, "skills", s, "SKILL.md")));

      if (pack.kind === "modular") {
        for (const s of packSkills) {
          expect(seen.has(s)).toBe(false);
          seen.add(s);
        }
      } else if (pack.name === "education-agent-skills") {
        expect(packSkills).toHaveLength(canonicalCount);
      }
    }

    expect(seen.size).toBe(canonicalCount);
  });
});

test.describe("Hosted MCP access control", () => {
  test.skip(
    !process.env.HOSTED_MCP_BASE_URL,
    "Set HOSTED_MCP_BASE_URL to run the production smoke test",
  );

  test("anonymous MCP requests fail fast with a token-required response", async ({ request }) => {
    const response = await request.post("/mcp", {
      headers: {
        "Content-Type": "application/json",
        Accept: "application/json, text/event-stream",
      },
      data: {
        jsonrpc: "2.0",
        id: 1,
        method: "tools/list",
      },
    });
    expect(response.status()).toBe(401);
    const body = await response.json();
    expect(body.error).toBe("Hosted MCP access token required");
  });
});
