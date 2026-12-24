$ErrorActionPreference = 'Stop'
$project = Split-Path -Parent $PSScriptRoot
$figureDirectory = Join-Path $project 'figures'
$figures = 'level-lines', 'feasible-caps', 'projection', 'convex-chord', 'lp-graph', 'line-search-bracket', 'dogleg-path'
$build = Join-Path $project ('.optimization-figures-' + [guid]::NewGuid())
New-Item -ItemType Directory -Path $build | Out-Null
$completed = $false

$previousTemp, $previousTmp, $previousTmpDir = $env:TEMP, $env:TMP, $env:TMPDIR
Push-Location -LiteralPath $project
try {
    $env:TEMP = $env:TMP = $env:TMPDIR = $build
    foreach ($name in $figures) {
        xelatex -interaction=nonstopmode -halt-on-error -file-line-error "-output-directory=$build" "figures/$name.tex" | Select-Object -Last 6
        if ($LASTEXITCODE -ne 0) {
            throw "XeLaTeX failed for $name. Logs are in $build."
        }
    }
    foreach ($name in $figures) {
        $source = Join-Path $build "$name.pdf"
        $destination = Join-Path $figureDirectory "$name.pdf"
        [IO.File]::WriteAllBytes($destination, [IO.File]::ReadAllBytes($source))
    }
    $completed = $true
}
finally {
    $env:TEMP, $env:TMP, $env:TMPDIR = $previousTemp, $previousTmp, $previousTmpDir
    Pop-Location
    if ($completed) {
        $projectResolved = (Resolve-Path -LiteralPath $project).Path
        $buildResolved = (Resolve-Path -LiteralPath $build).Path
        if ($buildResolved -eq (Join-Path $projectResolved (Split-Path -Leaf $build))) {
            Remove-Item -LiteralPath $buildResolved -Recurse -Force
        }
    }
}



