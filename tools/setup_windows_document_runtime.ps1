[CmdletBinding()]
param()

$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$MiKTeXId = "MiKTeX.MiKTeX"
$MiKTeXVersion = "25.12"
$PopplerId = "oschwartz10612.Poppler"
$PopplerVersion = "25.07.0-0"

if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
    throw "winget is required for the reproducible Windows document setup."
}

function Install-ExactPackage {
    param(
        [Parameter(Mandatory)][string]$Id,
        [Parameter(Mandatory)][string]$Version
    )

    & winget show --exact --id $Id --version $Version --accept-source-agreements | Out-Null
    if ($LASTEXITCODE -ne 0) {
        throw "winget could not confirm package $Id version $Version."
    }

    $installed = & winget list --exact --id $Id --accept-source-agreements |
        Out-String
    if ($LASTEXITCODE -eq 0) {
        $versionPattern = "\s$([regex]::Escape($Id))\s+$([regex]::Escape($Version))(?:\s|$)"
        if ($installed -notmatch $versionPattern) {
            throw "$Id is installed, but not at the required version $Version."
        }
        Write-Host "$Id version $Version is already installed."
        return
    }

    & winget install --exact --id $Id --version $Version --scope user --silent `
        --accept-package-agreements --accept-source-agreements --disable-interactivity
    if ($LASTEXITCODE -ne 0) {
        throw "winget failed to install $Id version $Version."
    }
}

Install-ExactPackage -Id $MiKTeXId -Version $MiKTeXVersion
Install-ExactPackage -Id $PopplerId -Version $PopplerVersion

# Put the dedicated Poppler package before MiKTeX, which also ships older
# Poppler executables. Resolve the winget path dynamically; do not record it.
$userPathParts = @(
    [Environment]::GetEnvironmentVariable("Path", "User").Split(";") |
        Where-Object { $_ }
)
$popplerPathParts = @(
    $userPathParts | Where-Object { $_ -like "*oschwartz10612.Poppler*" }
)
if ($popplerPathParts.Count -ne 1) {
    throw "Could not identify the installed Poppler PATH entry."
}
$orderedUserPathParts = @(
    $popplerPathParts
    $userPathParts | Where-Object { $_ -notlike "*oschwartz10612.Poppler*" }
)
$orderedUserPath = $orderedUserPathParts -join ";"
[Environment]::SetEnvironmentVariable("Path", $orderedUserPath, "User")

# New PATH entries are visible to future terminals. Refresh this process so the
# verification below works immediately without embedding installation paths.
$env:PATH = $orderedUserPath + ";" +
    [Environment]::GetEnvironmentVariable("Path", "Machine")

foreach ($command in ("lualatex", "xelatex", "pdftotext", "pdfinfo", "pdftoppm", "initexmf")) {
    if (-not (Get-Command $command -ErrorAction SilentlyContinue)) {
        throw "$command is still unavailable after installation. Open a new terminal and retry."
    }
}

& initexmf --set-config-value="[MPM]AutoInstall=1"
if ($LASTEXITCODE -ne 0) {
    throw "Could not enable MiKTeX user-level automatic package installation."
}

Write-Host "Installed document runtime:"
foreach ($command in ("lualatex", "xelatex")) {
    $executable = Get-Item -LiteralPath (Get-Command $command).Source
    Write-Host "$command version $($executable.VersionInfo.ProductVersion)"
}
Write-Host "pdftotext available (Poppler package $PopplerVersion installed)"
