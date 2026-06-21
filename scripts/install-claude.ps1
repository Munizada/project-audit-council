param(
    [ValidateSet("user", "project")]
    [string]$Scope = "user",
    [string]$ProjectPath = (Get-Location).Path,
    [switch]$Force,
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$Source = Join-Path $RepoRoot "skills/project-audit-council"

function Write-Step([string]$Message) {
    Write-Host "[install-claude] $Message"
}

if (-not (Test-Path -LiteralPath (Join-Path $Source "SKILL.md"))) {
    throw "Source skill not found: $Source"
}

if ($Scope -eq "user") {
    $Destination = Join-Path $HOME ".claude/skills/project-audit-council"
} else {
    $Destination = Join-Path $ProjectPath ".claude/skills/project-audit-council"
}

Write-Step "Source: $Source"
Write-Step "Destination: $Destination"
Write-Step "Repository: https://github.com/Munizada/project-audit-council"

if ((Test-Path -LiteralPath $Destination) -and -not $Force) {
    $answer = Read-Host "Destination exists. Overwrite '$Destination'? [y/N]"
    if ($answer -notin @("y", "Y", "yes", "YES")) {
        throw "Installation cancelled."
    }
}

if ($DryRun) {
    Write-Step "Dry run only. No files were copied."
    Write-Host "Invoke with: /project-audit-council audit this repository in deep mode. Do not modify files."
    exit 0
}

$parent = Split-Path -Parent $Destination
New-Item -ItemType Directory -Force -Path $parent | Out-Null
if (Test-Path -LiteralPath $Destination) {
    Remove-Item -LiteralPath $Destination -Recurse -Force
}
Copy-Item -LiteralPath $Source -Destination $Destination -Recurse -Force

Write-Step "Installed Project Audit Council for Claude Code."
Write-Host "Invoke with: /project-audit-council audit this repository in deep mode. Do not modify files."
