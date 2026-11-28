param(
    [Parameter(Mandatory=$true)][string]$Archive
)
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$archivePath = (Resolve-Path -LiteralPath $Archive).Path
$expectedArchive = 'a6c45c2427b8fd0218ffc722ecbf7ad532b159dbce02df79da75844e0992d896'
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $archivePath).Hash -ne $expectedArchive) {
    throw 'Archive SHA-256 mismatch. Use original S01 ZIP.'
}
$tmp = Join-Path ([System.IO.Path]::GetTempPath()) ("dudyk-sf-" + [guid]::NewGuid())
try {
    Expand-Archive -LiteralPath $archivePath -DestinationPath $tmp
    $items = @()
    foreach ($line in Get-Content -LiteralPath (Join-Path $root 'SHA256SUMS.txt')) {
        if ($line -notmatch '^([a-f0-9]{64})  ((?:figures|evidence)/[A-Za-z0-9_.-]+)$') {
            throw "Invalid manifest entry: $line"
        }
        $hash = $Matches[1]
        $rel = $Matches[2]
        $src = Join-Path $tmp $rel
        $dst = Join-Path $root $rel
        if ((Get-FileHash -Algorithm SHA256 -LiteralPath $src).Hash -ne $hash) {
            throw "Source SHA-256 mismatch: $rel"
        }
        if (Test-Path -LiteralPath $dst) {
            if ((Get-FileHash -Algorithm SHA256 -LiteralPath $dst).Hash -ne $hash) {
                throw "Refusing to overwrite changed file: $rel"
            }
        }
        $items += [pscustomobject]@{ Source=$src; Target=$dst; Hash=$hash; Relative=$rel }
    }
    if ($items.Count -ne 10) { throw 'Expected exactly ten assets.' }
    foreach ($item in $items) {
        New-Item -ItemType Directory -Path (Split-Path -Parent $item.Target) -Force | Out-Null
        if (-not (Test-Path -LiteralPath $item.Target)) {
            Copy-Item -LiteralPath $item.Source -Destination $item.Target
        }
        if ((Get-FileHash -Algorithm SHA256 -LiteralPath $item.Target).Hash -ne $item.Hash) {
            throw "Destination SHA-256 mismatch: $($item.Relative)"
        }
        Write-Host "Verified $($item.Relative)"
    }
    Write-Host 'All 10 assets verified. Commit figures and evidence to the current SF branch.'
}
finally {
    if (Test-Path -LiteralPath $tmp) { Remove-Item -LiteralPath $tmp -Recurse -Force }
}
