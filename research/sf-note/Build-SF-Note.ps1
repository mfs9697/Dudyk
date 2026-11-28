[CmdletBinding()]
param(
    [switch] $NoOpen
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$xelatex = (Get-Command xelatex -CommandType Application -ErrorAction Stop | Select-Object -First 1).Source
$root = $PSScriptRoot
$build = Join-Path $root 'build'
$work = Join-Path $build ('run-' + [guid]::NewGuid().ToString('N'))
$pdf = Join-Path $build 'main.pdf'
$success = $false

New-Item -ItemType Directory -Path $work -Force | Out-Null
Push-Location $root
try {
    for ($pass = 1; $pass -le 3; $pass++) {
        Write-Host "XeLaTeX pass $pass"
        & $xelatex '-interaction=nonstopmode' '-halt-on-error' '-file-line-error' "-output-directory=$work" 'main.tex'
        if ($LASTEXITCODE -ne 0) {
            throw "XeLaTeX pass $pass failed (exit $LASTEXITCODE)."
        }
        $log = Join-Path $work 'main.log'
        $rerun = Select-String -LiteralPath $log -Pattern 'Label\(s\) may have changed|Rerun to get cross-references right|Rerun to get outlines right|rerunfilecheck Warning' | Select-Object -First 1
        if ($pass -ge 2 -and $null -eq $rerun) { break }
    }

    $blockingPattern = 'undefined (citations|references)|(?:Citation|Reference) .{0,100} undefined|Missing character:|duplicate ignored|[Ii]gnoring duplicate destination|Label\(s\) may have changed|Rerun to get cross-references right|Rerun to get outlines right|rerunfilecheck Warning'
    $issue = Select-String -LiteralPath (Join-Path $work 'main.log') -Pattern $blockingPattern | Select-Object -First 1
    if ($null -ne $issue) {
        throw "Build verification failed: $($issue.Line)"
    }

    $candidate = Join-Path $work 'main.pdf'
    if (-not (Test-Path -LiteralPath $candidate -PathType Leaf)) {
        throw 'XeLaTeX did not produce main.pdf.'
    }

    Copy-Item -LiteralPath (Join-Path $work 'main.log') -Destination (Join-Path $build 'main.log') -Force
    Copy-Item -LiteralPath $candidate -Destination $pdf -Force
    $hash = Get-FileHash -Algorithm SHA256 -LiteralPath $pdf
    $success = $true
    Write-Host "PDF: $pdf"
    Write-Host "SHA-256: $($hash.Hash)"
}
finally {
    Pop-Location
    if ($success) {
        Remove-Item -LiteralPath $work -Recurse -Force
    }
    else {
        Write-Warning "Build failed. Temporary output and logs retained at: $work"
    }
}

if (-not $NoOpen) {
    try {
        Start-Process -FilePath $pdf -ErrorAction Stop
    }
    catch {
        Write-Warning "PDF was built, but could not be opened automatically: $($_.Exception.Message)"
    }
}
