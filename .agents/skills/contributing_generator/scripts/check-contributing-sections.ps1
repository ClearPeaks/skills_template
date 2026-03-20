param(
    [Parameter(Mandatory = $true)]
    [string]$ContributingPath
)

$requiredHeadings = @(
    "## Getting Started",
    "## Development Workflow",
    "## Quality Checks",
    "## Pull Requests",
    "## Notes For Contributors"
)

if (-not (Test-Path -Path $ContributingPath -PathType Leaf)) {
    Write-Error "CONTRIBUTING file not found: $ContributingPath"
    exit 2
}

$content = Get-Content -Path $ContributingPath -Raw
$missing = New-Object System.Collections.Generic.List[string]

if (-not ($content -match '(?m)^# .+')) {
    $missing.Add('# Contributing')
}

foreach ($heading in $requiredHeadings) {
    if ($content -notmatch "(?m)^$([regex]::Escape($heading))\s*$") {
        $missing.Add($heading)
    }
}

if ($missing.Count -gt 0) {
    Write-Output "Missing required CONTRIBUTING sections:"
    foreach ($heading in $missing) {
        Write-Output "- $heading"
    }
    exit 1
}

Write-Output "CONTRIBUTING sections check passed: $ContributingPath"
