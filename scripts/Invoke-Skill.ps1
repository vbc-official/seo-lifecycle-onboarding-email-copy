<#
.SYNOPSIS
PowerShell runner for standalone skill repository seo-lifecycle-onboarding-email-copy.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/seo-lifecycle-onboarding-email-copy'
)

$ErrorActionPreference = 'Stop'
$SkillId = '316'
$SkillSlug = 'seo-lifecycle-onboarding-email-copy'
$RepoUrl = 'https://github.com/vbc-official/seo-lifecycle-onboarding-email-copy.git'

$RequiredInputs = @(
    @{ Field = 'Activation Milestone (''Aha'' Moment)'; Detail = 'The exact in-app event(s) that correlate with long-term retention (for example, ''connected data source + invited 1 teammate'').' },
    @{ Field = 'Trial / Plan Structure'; Detail = 'Free tier vs. 14-day trial rules, upgrade triggers, and common friction points.' },
    @{ Field = 'Available Event Signals'; Detail = 'Product analytics / CDP events available in the ESP (`signup`, `project_created`, `plan_expired`, `canceled`).' },
    @{ Field = 'Sender Persona & Support Links'; Detail = 'Founder/CSM sender identity, help docs, quickstart video, and booking link.' }
)
$Checklist = @(
    'Lifecycle flow diagram specifying triggers, delays, suppression rules, and exit goals.',
    'Complete email copy deck (Welcome, 2-3 Activation Nudges, Milestone Congrats, 3 Trial-Conversion, 2 Win-Back).',
    'Subject lines, preview text, and dynamic personalization variable tags.',
    'QA checklist for event triggers, link tracking, and dark-mode plain-text readability.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Behavior-Triggered Onboarding, Activation, and Win-Back Emails'
            Category = 'SEO, Content & Copywriting'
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
