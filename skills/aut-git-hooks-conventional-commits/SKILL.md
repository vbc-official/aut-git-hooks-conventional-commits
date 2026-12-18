---
name: aut-git-hooks-conventional-commits
description: >-
  Use when: Enforcing consistent formatting, linting, and secret scanning before code ever reaches a remote branch. Configures fast local Git hooks, commitlint Conventional Commits enforcement, secret scanning, and automated semantic-release or git-cliff changelog generation across repositories. Produces: Declarative hook config (`lefthook.yml`, `.pre-commit-config.yaml`, or `.husky/`). | Kích hoạt khi cần: Cấu hình Pre-Commit Hook, Conventional Commits và tạo Changelog tự động - Thiết lập Git hook cục bộ tốc độ cao, kiểm tra chuẩn Conventional Commits với commitlint, quét lộ bí mật và tự động xuất changelog bằng semantic-release hoặc git-cliff..
---

# Pre-Commit Hooks, Conventional Commits, and Automated Changelogs (Cấu hình Pre-Commit Hook, Conventional Commits và tạo Changelog tự động)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Workflow Automation & Scripting | **Repository:** `vbc-official/aut-git-hooks-conventional-commits`
> **VI Summary:** Thiết lập Git hook cục bộ tốc độ cao, kiểm tra chuẩn Conventional Commits với commitlint, quét lộ bí mật và tự động xuất changelog bằng semantic-release hoặc git-cliff.

## 1. When to Use / Khi nào kích hoạt
- Enforcing consistent formatting, linting, and secret scanning before code ever reaches a remote branch.
- Standardizing commit messages with Conventional Commits (`feat:`, `fix:`, `chore:`) to automate SemVer bumps and changelogs.
- Replacing slow, fragile `.git/hooks` shell scripts with declarative `pre-commit`, `husky`, or `lefthook` configs.
- Setting up CI verification so local hook bypasses (`--no-verify`) cannot merge non-compliant commits.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Keep `pre-commit` hooks fast (under 3-5 seconds) by running only on staged files (`{staged_files}`); defer full test suites to `pre-push` or CI.
- Enforce Conventional Commits in `commit-msg` locally AND in PR/CI checks so automation never breaks on malformed history.
- Include a fast secret-detection hook (`gitleaks` or `detect-secrets`) to block accidental API key commits.
- Generate `CHANGELOG.md` deterministically from Git history (`git-cliff`, `release-please`, or `semantic-release`) rather than manual edits.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Repository Stack & Language** | Primary languages (Node/TS, Python, Go, Rust, or polyglot) and existing package manager. |
| **Hook Runner Preference** | Tool choice: `husky` + `lint-staged` (JS/TS), `pre-commit` (Python/polyglot), or `lefthook` (single Go binary). |
| **Commit & Versioning Convention** | Conventional Commits scopes, SemVer policy (`0.x` vs `1.x`), and changelog grouping rules. |
| **CI Provider** | GitHub Actions, GitLab CI, or Bitbucket Pipelines for server-side enforcement and release tagging. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Conventional Commit format: `<type>[optional scope][!]: <description>` (imperative mood, lowercase description, <= 72 chars header).
- SemVer mapping: `fix:` -> `PATCH`, `feat:` -> `MINOR`, `BREAKING CHANGE:` or `!:` -> `MAJOR`.
- Bypass policy: local `--no-verify` is allowed for WIP commits only if CI enforces commitlint on PR merge/squash.
- Staged-only rule: never run `prettier --write .` on the whole repo inside `pre-commit` without re-staging or scoping to staged files.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Running `eslint` or `pytest` across the entire repo on every commit, causing developers to disable hooks with `--no-verify`.
- [!] Forgetting to handle squash-merge PR titles in GitHub Actions, resulting in `Merge pull request #123` breaking changelog generation.
- [!] Allowing auto-fixers in `pre-commit` to modify files without failing or re-staging, leaving unstaged fixes out of the commit.

### Verification Checklist
- [ ] Declarative hook config (`lefthook.yml`, `.pre-commit-config.yaml`, or `.husky/`).
- [ ] Staged-file linter/formatter + secret-scanning hook enabled.
- [ ] `commit-msg` Conventional Commits validation locally and in CI.
- [ ] Automated changelog config (`cliff.toml` or release workflow) tested with a dry run.
