param(
    [Parameter(Mandatory = $true)]
    [string]$ReadmePath
)

$requiredHeadings = @(
    "## Overview",
    "## Main Workflows",
    "## Endpoints",
    "## Project Structure",
    "## Prerequisites",
    "## Local Setup",
    "## Required Secrets / Environment Variables",
    "## Development Commands",
    "## Operational Notes"
)

if (-not (Test-Path -Path $ReadmePath -PathType Leaf)) {
    Write-Error "README not found: $ReadmePath"
    exit 2
}

$content = Get-Content -Path $ReadmePath -Raw
$missing = New-Object System.Collections.Generic.List[string]

if (-not ($content -match '(?m)^# .+')) {
    $missing.Add('# Project Name')
}

foreach ($heading in $requiredHeadings) {
    if ($content -notmatch "(?m)^$([regex]::Escape($heading))\s*$") {
        $missing.Add($heading)
    }
}

if ($missing.Count -gt 0) {
    Write-Output "Missing required README sections:"
    foreach ($heading in $missing) {
        Write-Output "- $heading"
    }
    exit 1
}

Write-Output "README sections check passed: $ReadmePath"
