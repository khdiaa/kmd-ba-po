param(
    [string]$Target = (Join-Path $HOME ".claude\skills"),
    [switch]$Force
)
$ErrorActionPreference = "Stop"
$src = Join-Path $PSScriptRoot "skills\ba-po"
$dst = Join-Path $Target "kmd-ba-po"
if (Test-Path $dst) {
    if (-not $Force) { Write-Error "$dst already exists. Re-run with -Force to replace it."; exit 1 }
    Remove-Item -Recurse -Force $dst
}
New-Item -ItemType Directory -Force $Target | Out-Null
Copy-Item -Recurse $src $dst
Get-ChildItem $dst -Recurse -Directory -Filter "__pycache__" | Remove-Item -Recurse -Force
Write-Output "Installed KMD BA-PO to $dst"
