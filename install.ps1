param([Parameter(Mandatory = $true)][string]$Project)

$ErrorActionPreference = 'Stop'
$targetRoot = (Resolve-Path -LiteralPath $Project).Path
$targetAgents = Join-Path $targetRoot 'AGENTS.md'

if (-not (Test-Path -LiteralPath $targetAgents)) {
    [IO.File]::Copy((Join-Path $PSScriptRoot 'AGENTS.md'), $targetAgents)
}
foreach ($skillName in @('marco-teorico-sistemas', 'tesis-capitulo-3-metodologia')) {
    $skillPath = ".agents/skills/$skillName"
    $targetSkill = Join-Path $targetRoot $skillPath
    if (-not (Test-Path -LiteralPath $targetSkill)) {
        New-Item -ItemType Directory -Path (Split-Path -Parent $targetSkill) -Force | Out-Null
        Copy-Item -LiteralPath (Join-Path $PSScriptRoot $skillPath) -Destination $targetSkill -Recurse
    }
    if (-not (Test-Path -LiteralPath (Join-Path $targetSkill 'SKILL.md'))) {
        throw "No se pudo instalar la habilidad en $targetSkill"
    }
    Write-Host "Habilidad disponible en $targetSkill"
}
