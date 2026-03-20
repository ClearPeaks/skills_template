param(
    [Parameter(Mandatory = $true)]
    [string]$ReadmePath,

    [Parameter(Mandatory = $true)]
    [string]$ContributingPath
)

$missing = New-Object System.Collections.Generic.List[string]

if (-not (Test-Path -Path $ReadmePath -PathType Leaf)) {
    $missing.Add("README")
}

if (-not (Test-Path -Path $ContributingPath -PathType Leaf)) {
    $missing.Add("CONTRIBUTING")
}

if ($missing.Count -gt 0) {
    Write-Error "Missing generated documentation files:"
    foreach ($item in $missing) {
        Write-Output "- $item"
    }
    exit 1
}

Write-Output "Documentation bundle check passed: $ReadmePath and $ContributingPath"
