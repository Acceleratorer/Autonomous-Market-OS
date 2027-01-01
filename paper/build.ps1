# Build the paper with tectonic (PATH, or the copy bundled with Codex).
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$t = (Get-Command tectonic -ErrorAction SilentlyContinue).Source
if (-not $t) { $t = "$env:USERPROFILE\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\tectonic\tectonic.exe" }
New-Item -ItemType Directory -Force build | Out-Null
& $t -X compile --keep-logs --keep-intermediates --outdir build main.tex
if ($LASTEXITCODE -ne 0) { throw 'Build failed, see build\main.log' }
