<#
.SYNOPSIS
PowerShell runner for standalone skill repository aut-git-hooks-conventional-commits.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/aut-git-hooks-conventional-commits'
)

$ErrorActionPreference = 'Stop'
$SkillId = '231'
$SkillSlug = 'aut-git-hooks-conventional-commits'
$RepoUrl = 'https://github.com/vbc-official/aut-git-hooks-conventional-commits.git'

$RequiredInputs = @(
    @{ Field = 'Repository Stack & Language'; Detail = 'Primary languages (Node/TS, Python, Go, Rust, or polyglot) and existing package manager.' },
    @{ Field = 'Hook Runner Preference'; Detail = 'Tool choice: `husky` + `lint-staged` (JS/TS), `pre-commit` (Python/polyglot), or `lefthook` (single Go binary).' },
    @{ Field = 'Commit & Versioning Convention'; Detail = 'Conventional Commits scopes, SemVer policy (`0.x` vs `1.x`), and changelog grouping rules.' },
    @{ Field = 'CI Provider'; Detail = 'GitHub Actions, GitLab CI, or Bitbucket Pipelines for server-side enforcement and release tagging.' }
)
$Checklist = @(
    'Declarative hook config (`lefthook.yml`, `.pre-commit-config.yaml`, or `.husky/`).',
    'Staged-file linter/formatter + secret-scanning hook enabled.',
    '`commit-msg` Conventional Commits validation locally and in CI.',
    'Automated changelog config (`cliff.toml` or release workflow) tested with a dry run.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Pre-Commit Hooks, Conventional Commits, and Automated Changelogs'
            Category = 'Workflow Automation & Scripting'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
