param(
    [ValidateSet('all', 'color', 'print')]
    [string]$Edition = 'all',
    [string]$XeLaTeX = 'xelatex',
    [ValidateRange(2, 5)]
    [int]$Passes = 3
)

$ErrorActionPreference = 'Stop'
$compiler = Get-Command -Name $XeLaTeX -CommandType Application -ErrorAction Stop
$editions = if ($Edition -eq 'all') { @('color', 'print') } else { @($Edition) }
$completedEditions = @()
$savedTemp = $env:TEMP
$savedTmp = $env:TMP
$savedTmpDir = $env:TMPDIR
Push-Location -LiteralPath $PSScriptRoot
try {
    # Keep compiler scratch files beside the project for this run only.
    $scratch = (New-Item -ItemType Directory -Force -Path 'build/temp').FullName
    $env:TEMP = $scratch
    $env:TMP = $scratch
    $env:TMPDIR = $scratch
    foreach ($currentEdition in $editions) {
        foreach ($currentPass in 1..$Passes) {
            & $compiler.Source '-halt-on-error' '-interaction=nonstopmode' '-file-line-error' '-recorder' '-output-directory=build' "main-$currentEdition.tex"
            if ($LASTEXITCODE -ne 0) {
                throw "XeLaTeX failed: $currentEdition, pass $currentPass. See build/main-$currentEdition.log."
            }
        }
        $log = Get-Content -LiteralPath "build/main-$currentEdition.log" -Raw -Encoding UTF8
        if ($log -match 'undefined references|Reference .+ undefined|multiply defined|Missing character:|LaTeX Error:|LaTeX Font Warning:|Overfull \\[hv]box|Label\(s\) may have changed') {
            throw "Unresolved references, duplicate labels, missing glyphs, substituted fonts, overflow, or unstable labels: build/main-$currentEdition.log."
        }
        if (-not (Test-Path -LiteralPath "build/main-$currentEdition.pdf" -PathType Leaf)) {
            throw "Expected PDF not found: build/main-$currentEdition.pdf."
        }
        $completedEditions += $currentEdition
    }
    # Publish only after every requested edition has compiled and passed checks.
    foreach ($currentEdition in $completedEditions) {
        Copy-Item -LiteralPath "build/main-$currentEdition.pdf" -Destination "main-$currentEdition.pdf" -Force
    }
} finally {
    $env:TEMP = $savedTemp
    $env:TMP = $savedTmp
    $env:TMPDIR = $savedTmpDir
    Pop-Location
}
