[CmdletBinding()]
param()

$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$RepoRoot = Split-Path -Parent $PSScriptRoot
$Contact = Join-Path $RepoRoot "documents/private/contact.md"
$CvSource = Join-Path $RepoRoot "cv/main_synthetic_fullstack_intern_test.tex"
$CvPdf = Join-Path $RepoRoot "cv/main_synthetic_fullstack_intern_test.pdf"
$CoverSource = Join-Path $RepoRoot "cover_letters/cover_synthetic_fullstack_intern_test.tex"
$CoverPdf = Join-Path $RepoRoot "cover_letters/cover_synthetic_fullstack_intern_test.pdf"
$Marker = "SYNTHETIC TEST ARTIFACT - NOT A REAL VACANCY OR APPLICATION"

$env:PATH = [Environment]::GetEnvironmentVariable("Path", "User") + ";" +
    [Environment]::GetEnvironmentVariable("Path", "Machine")

foreach ($command in ("lualatex", "xelatex", "pdftotext", "pdfinfo")) {
    if (-not (Get-Command $command -ErrorAction SilentlyContinue)) {
        throw "$command is required. Run tools/setup_windows_document_runtime.ps1 first."
    }
}

$Python = Join-Path $RepoRoot ".venv/Scripts/python.exe"
if (-not (Test-Path -LiteralPath $Python)) {
    $Python = (Get-Command python -ErrorAction Stop).Source
}

& $Python (Join-Path $PSScriptRoot "generate_synthetic_documents.py")
if ($LASTEXITCODE -ne 0) {
    throw "Synthetic source generation failed."
}

function Invoke-PrivateCompile {
    param(
        [Parameter(Mandatory)][string]$Engine,
        [Parameter(Mandatory)][string]$Directory,
        [Parameter(Mandatory)][string]$Source,
        [Parameter(Mandatory)][string]$OutputLog
    )

    $ErrorLog = "$OutputLog.stderr"
    $process = Start-Process -FilePath (Get-Command $Engine).Source `
        -ArgumentList @(
            "-interaction=batchmode",
            "-halt-on-error",
            (Split-Path -Leaf $Source)
        ) `
        -WorkingDirectory $Directory `
        -Wait -PassThru -WindowStyle Hidden `
        -RedirectStandardOutput $OutputLog `
        -RedirectStandardError $ErrorLog
    if ($process.ExitCode -ne 0) {
        throw "$Engine failed. Private compiler output was suppressed."
    }
}

$CvCompileLog = Join-Path $RepoRoot "cv/main_synthetic_fullstack_intern_test.compile.txt"
$CoverCompileLog = Join-Path $RepoRoot "cover_letters/cover_synthetic_fullstack_intern_test.compile.txt"

$cleanupTargets = @(
    $CvCompileLog,
    "$CvCompileLog.stderr",
    $CoverCompileLog,
    "$CoverCompileLog.stderr",
    (Join-Path $RepoRoot "cv/main_synthetic_fullstack_intern_test.aux"),
    (Join-Path $RepoRoot "cv/main_synthetic_fullstack_intern_test.log"),
    (Join-Path $RepoRoot "cv/main_synthetic_fullstack_intern_test.out"),
    (Join-Path $RepoRoot "cover_letters/cover_synthetic_fullstack_intern_test.aux"),
    (Join-Path $RepoRoot "cover_letters/cover_synthetic_fullstack_intern_test.log"),
    (Join-Path $RepoRoot "cover_letters/cover_synthetic_fullstack_intern_test.out")
)

try {
    Invoke-PrivateCompile -Engine "lualatex" -Directory (Split-Path $CvSource) `
        -Source $CvSource -OutputLog $CvCompileLog
    Invoke-PrivateCompile -Engine "xelatex" -Directory (Split-Path $CoverSource) `
        -Source $CoverSource -OutputLog $CoverCompileLog

    & $Python (Join-Path $PSScriptRoot "verify_pdf.py") $CvPdf --pages 1 `
        --min-chars 500 --contains $Marker --contains "FoodStory" `
        --private-contact-file $Contact --ats-readable
    if ($LASTEXITCODE -ne 0) {
        throw "Synthetic CV PDF verification failed."
    }

    & $Python (Join-Path $PSScriptRoot "verify_pdf.py") $CoverPdf --pages 1 `
        --min-chars 500 --contains $Marker --contains "not a real application" `
        --private-contact-file $Contact --ats-readable
    if ($LASTEXITCODE -ne 0) {
        throw "Synthetic cover-letter PDF verification failed."
    }

    foreach ($pdf in ($CvPdf, $CoverPdf)) {
        $pages = (& pdfinfo $pdf | Select-String "^Pages:\s+(\d+)").Matches.Groups[1].Value
        Write-Host "$(Split-Path -Leaf $pdf): pages=$pages, readable_text=true, private_contact_present=true"
    }
}
finally {
    foreach ($target in $cleanupTargets) {
        if (Test-Path -LiteralPath $target) {
            Remove-Item -LiteralPath $target -Force
        }
    }
}

Write-Host "Synthetic PDFs compiled and verified. Nothing was submitted or sent."
