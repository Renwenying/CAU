$ErrorActionPreference = 'Stop'
$project = Split-Path -Parent $PSScriptRoot
$build = Join-Path $project ('.optimization-notes-' + [guid]::NewGuid())
New-Item -ItemType Directory -Path $build | Out-Null
$completed = $false

$previousTemp, $previousTmp, $previousTmpDir = $env:TEMP, $env:TMP, $env:TMPDIR
Push-Location -LiteralPath $project
try {
    $env:TEMP = $env:TMP = $env:TMPDIR = $build
    foreach ($mode in 'color', 'print') {
        $entry = "main-$mode"
        $log = Join-Path $build "$entry.log"
        for ($pass = 1; $pass -le 4; $pass++) {
            $run = & xelatex -interaction=nonstopmode -halt-on-error -file-line-error "-output-directory=$build" "$entry.tex"
            if ($LASTEXITCODE -ne 0) {
                $run | Select-Object -Last 25
                throw "XeLaTeX failed for $entry. The log is $log."
            }
            if ($pass -gt 1 -and -not (Select-String -Quiet -LiteralPath $log -Pattern 'Rerun to get|Please rerun|Label\(s\) may have changed|undefined references')) {
                break
            }
        }
        if (Select-String -Quiet -LiteralPath $log -Pattern 'Rerun to get|Please rerun|undefined references|multiply defined labels|Missing character|destination with the same identifier') {
            throw "Unresolved LaTeX warnings in $log."
        }
    }
    foreach ($mode in 'color', 'print') {
        $name = "main-$mode.pdf"
        $compiled = Join-Path $build $name
        $destination = Join-Path $project $name
        [IO.File]::WriteAllBytes($destination, [IO.File]::ReadAllBytes($compiled))
        Write-Output $destination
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




