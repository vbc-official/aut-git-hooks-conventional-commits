# Pre-Commit Hooks, Conventional Commits, and Automated Changelogs (Cấu hình Pre-Commit Hook, Conventional Commits và tạo Changelog tự động)

> **Category / Danh mục:** Workflow Automation & Scripting | **Repository:** `vbc-official/aut-git-hooks-conventional-commits` | **License:** MIT

- **EN:** Configures fast local Git hooks, commitlint Conventional Commits enforcement, secret scanning, and automated semantic-release or git-cliff changelog generation across repositories.
- **VI:** **Cấu hình Pre-Commit Hook, Conventional Commits và tạo Changelog tự động** - Thiết lập Git hook cục bộ tốc độ cao, kiểm tra chuẩn Conventional Commits với commitlint, quét lộ bí mật và tự động xuất changelog bằng semantic-release hoặc git-cliff.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Pre-Commit Hooks, Conventional Commits, and Automated Changelogs** (**Cấu hình Pre-Commit Hook, Conventional Commits và tạo Changelog tự động**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Enforcing consistent formatting, linting, and secret scanning before code ever reaches a remote branch.
- Standardizing commit messages with Conventional Commits (`feat:`, `fix:`, `chore:`) to automate SemVer bumps and changelogs.
- Replacing slow, fragile `.git/hooks` shell scripts with declarative `pre-commit`, `husky`, or `lefthook` configs.
- Setting up CI verification so local hook bypasses (`--no-verify`) cannot merge non-compliant commits.

**Sample Prompts (EN / VI):**
- *"Use `aut-git-hooks-conventional-commits` to execute Pre-Commit Hooks, Conventional Commits, and Automated Changelogs for my current project."*
- *"Áp dụng skill `aut-git-hooks-conventional-commits` (Cấu hình Pre-Commit Hook, Conventional Commits và tạo Changelog tự động) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Pre-Commit Hooks, Conventional Commits, and Automated Changelogs."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Keep `pre-commit` hooks fast (under 3-5 seconds) by running only on staged files (`{staged_files}`); defer full test suites to `pre-push` or CI.
- Enforce Conventional Commits in `commit-msg` locally AND in PR/CI checks so automation never breaks on malformed history.
- Include a fast secret-detection hook (`gitleaks` or `detect-secrets`) to block accidental API key commits.
- Generate `CHANGELOG.md` deterministically from Git history (`git-cliff`, `release-please`, or `semantic-release`) rather than manual edits.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Repository Stack & Language** | Primary languages (Node/TS, Python, Go, Rust, or polyglot) and existing package manager. |
| **Hook Runner Preference** | Tool choice: `husky` + `lint-staged` (JS/TS), `pre-commit` (Python/polyglot), or `lefthook` (single Go binary). |
| **Commit & Versioning Convention** | Conventional Commits scopes, SemVer policy (`0.x` vs `1.x`), and changelog grouping rules. |
| **CI Provider** | GitHub Actions, GitLab CI, or Bitbucket Pipelines for server-side enforcement and release tagging. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Repository Stack & Language": "<Primary languages (Node/TS, Python, Go, Rust, or>",
  "Hook Runner Preference": "<Tool choice: `husky` + `lint-staged` (JS/TS), `p>",
  "Commit & Versioning Convention": "<Conventional Commits scopes, SemVer policy (`0.x>",
  "CI Provider": "<GitHub Actions, GitLab CI, or Bitbucket Pipeline>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Install and Configure Hook Runner
  - Initialize `lefthook.yml`, `.pre-commit-config.yaml`, or `husky` + `lint-staged` in the repository root.
  - Configure `pre-commit` to run formatters/linters strictly against staged files and abort on unformatted diffs.

### Step 2: Add Secret Scanning and Hygiene Checks
  - Add `gitleaks protect --staged` or `detect-secrets` to block credentials, private keys, and `.env` files.
  - Include basic hygiene checks: trailing whitespace, large file size limit (e.g., > 5MB), and merge conflict markers.

### Step 3: Enforce Conventional Commits on commit-msg
  - Wire `commitlint` or a `commit-msg` regex/CLI check enforcing `^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)(\([a-z0-9-]+\))?!?: .+`.
  - Document allowed commit types and scopes in `CONTRIBUTING.md`.

### Step 4: Automate Changelog and Release Tagging
  - Configure `git-cliff` (`cliff.toml`), `release-please`, or `semantic-release` to map `feat` -> minor, `fix` -> patch, and `BREAKING CHANGE` / `!:` -> major.
  - Add a CI workflow that validates commit messages on PRs and opens/updates a release PR or tag on merge to `main`.

### Step 5: Verify Developer Onboarding Flow
  - Test a fresh clone or hook install command (`lefthook install` / `pre-commit install`) and confirm hooks activate automatically.
  - Test both a failing commit (secret or bad message) and a passing commit + dry-run changelog generation.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Conventional Commit format: `<type>[optional scope][!]: <description>` (imperative mood, lowercase description, <= 72 chars header).
- SemVer mapping: `fix:` -> `PATCH`, `feat:` -> `MINOR`, `BREAKING CHANGE:` or `!:` -> `MAJOR`.
- Bypass policy: local `--no-verify` is allowed for WIP commits only if CI enforces commitlint on PR merge/squash.
- Staged-only rule: never run `prettier --write .` on the whole repo inside `pre-commit` without re-staging or scoping to staged files.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Running `eslint` or `pytest` across the entire repo on every commit, causing developers to disable hooks with `--no-verify`.
- [!] Forgetting to handle squash-merge PR titles in GitHub Actions, resulting in `Merge pull request #123` breaking changelog generation.
- [!] Allowing auto-fixers in `pre-commit` to modify files without failing or re-staging, leaving unstaged fixes out of the commit.

### Verification Checklist
- [ ] Declarative hook config (`lefthook.yml`, `.pre-commit-config.yaml`, or `.husky/`).
- [ ] Staged-file linter/formatter + secret-scanning hook enabled.
- [ ] `commit-msg` Conventional Commits validation locally and in CI.
- [ ] Automated changelog config (`cliff.toml` or release workflow) tested with a dry run.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/aut-git-hooks-conventional-commits.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\aut-git-hooks-conventional-commits` (Windows) or `~/.gemini/config/plugins/aut-git-hooks-conventional-commits` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/aut-git-hooks-conventional-commits/` into `.agents/skills/aut-git-hooks-conventional-commits` or `.claude/skills/aut-git-hooks-conventional-commits`.

### Repository Layout / Cấu trúc tệp
```text
aut-git-hooks-conventional-commits/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/aut-git-hooks-conventional-commits/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
