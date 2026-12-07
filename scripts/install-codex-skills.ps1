[CmdletBinding()]
param(
    [string]$Destination = $(if ($env:CODEX_HOME) { Join-Path $env:CODEX_HOME 'skills' } else { Join-Path $env:USERPROFILE '.codex/skills' })
)
$ErrorActionPreference = 'Stop'
$repoRoot = Split-Path $PSScriptRoot -Parent
$names = @('diagram-architecture', 'diagram-data', 'diagram-decision', 'diagram-plan', 'diagram-process', 'diagram-review')

# Check all destinations before writing; never overwrite an existing skill.
foreach ($name in $names) {
    if (-not (Test-Path -LiteralPath (Join-Path $repoRoot "skills/$name/SKILL.md"))) {
        throw "Missing source skill: $name"
    }
    if (Test-Path -LiteralPath (Join-Path $Destination $name)) {
        throw "Skill already exists: $(Join-Path $Destination $name). Review it before replacing."
    }
}
New-Item -ItemType Directory -Path $Destination -Force | Out-Null
foreach ($name in $names) {
    $source = Join-Path $repoRoot "skills/$name"
    $target = Join-Path $Destination $name
    & robocopy.exe $source $target /E /XD __pycache__ /XF *.pyc /NFL /NDL /NJH /NJS /NP | Out-Null
    if ($LASTEXITCODE -ge 8) { throw "Copy failed for $name (robocopy exit $LASTEXITCODE)" }
    Copy-Item -LiteralPath (Join-Path $repoRoot 'LICENSE') -Destination (Join-Path $target 'LICENSE')
    Write-Output "Installed $name -> $target"
}
# Robocopy uses nonzero success codes; do not expose them as script failure.
$global:LASTEXITCODE = 0
