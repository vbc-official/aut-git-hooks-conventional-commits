import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
  "id": "231",
  "slug": "aut-git-hooks-conventional-commits",
  "title": "Pre-Commit Hooks, Conventional Commits, and Automated Changelogs",
  "description": "Configures fast local Git hooks, commitlint Conventional Commits enforcement, secret scanning, and automated semantic-release or git-cliff changelog generation across repositories.",
  "category": "Workflow Automation & Scripting",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Repository Stack & Language",
      "detail": "Primary languages (Node/TS, Python, Go, Rust, or polyglot) and existing package manager."
    },
    {
      "field": "Hook Runner Preference",
      "detail": "Tool choice: `husky` + `lint-staged` (JS/TS), `pre-commit` (Python/polyglot), or `lefthook` (single Go binary)."
    },
    {
      "field": "Commit & Versioning Convention",
      "detail": "Conventional Commits scopes, SemVer policy (`0.x` vs `1.x`), and changelog grouping rules."
    },
    {
      "field": "CI Provider",
      "detail": "GitHub Actions, GitLab CI, or Bitbucket Pipelines for server-side enforcement and release tagging."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Install and Configure Hook Runner",
      "actions": [
        "Initialize `lefthook.yml`, `.pre-commit-config.yaml`, or `husky` + `lint-staged` in the repository root.",
        "Configure `pre-commit` to run formatters/linters strictly against staged files and abort on unformatted diffs."
      ]
    },
    {
      "stepTitle": "Add Secret Scanning and Hygiene Checks",
      "actions": [
        "Add `gitleaks protect --staged` or `detect-secrets` to block credentials, private keys, and `.env` files.",
        "Include basic hygiene checks: trailing whitespace, large file size limit (e.g., > 5MB), and merge conflict markers."
      ]
    },
    {
      "stepTitle": "Enforce Conventional Commits on commit-msg",
      "actions": [
        "Wire `commitlint` or a `commit-msg` regex/CLI check enforcing `^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)(\\([a-z0-9-]+\\))?!?: .+`.",
        "Document allowed commit types and scopes in `CONTRIBUTING.md`."
      ]
    },
    {
      "stepTitle": "Automate Changelog and Release Tagging",
      "actions": [
        "Configure `git-cliff` (`cliff.toml`), `release-please`, or `semantic-release` to map `feat` -> minor, `fix` -> patch, and `BREAKING CHANGE` / `!:` -> major.",
        "Add a CI workflow that validates commit messages on PRs and opens/updates a release PR or tag on merge to `main`."
      ]
    },
    {
      "stepTitle": "Verify Developer Onboarding Flow",
      "actions": [
        "Test a fresh clone or hook install command (`lefthook install` / `pre-commit install`) and confirm hooks activate automatically.",
        "Test both a failing commit (secret or bad message) and a passing commit + dry-run changelog generation."
      ]
    }
  ],
  "rules": [
    "Conventional Commit format: `<type>[optional scope][!]: <description>` (imperative mood, lowercase description, <= 72 chars header).",
    "SemVer mapping: `fix:` -> `PATCH`, `feat:` -> `MINOR`, `BREAKING CHANGE:` or `!:` -> `MAJOR`.",
    "Bypass policy: local `--no-verify` is allowed for WIP commits only if CI enforces commitlint on PR merge/squash.",
    "Staged-only rule: never run `prettier --write .` on the whole repo inside `pre-commit` without re-staging or scoping to staged files."
  ],
  "pitfalls": [
    "Running `eslint` or `pytest` across the entire repo on every commit, causing developers to disable hooks with `--no-verify`.",
    "Forgetting to handle squash-merge PR titles in GitHub Actions, resulting in `Merge pull request #123` breaking changelog generation.",
    "Allowing auto-fixers in `pre-commit` to modify files without failing or re-staging, leaving unstaged fixes out of the commit."
  ],
  "checklist": [
    "Declarative hook config (`lefthook.yml`, `.pre-commit-config.yaml`, or `.husky/`).",
    "Staged-file linter/formatter + secret-scanning hook enabled.",
    "`commit-msg` Conventional Commits validation locally and in CI.",
    "Automated changelog config (`cliff.toml` or release workflow) tested with a dry run."
  ]
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
