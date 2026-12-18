#!/usr/bin/env python3
"""Python runner and input validator for aut-git-hooks-conventional-commits."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
