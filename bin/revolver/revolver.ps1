<#
.SYNOPSIS
  PowerShell front door to the revolver, for the loop harness and the gates.

.DESCRIPTION
  Thin wrapper over bin/revolver/cli.mjs so PowerShell callers do not have to
  know the node invocation. Exit codes pass straight through and callers MUST
  treat any non-zero as "do not use this output":

    0  a chamber answered
    1  bad input / config error
    2  BLOCKED - class gate or egress guard. Nothing left the box.
    3  no usable chamber for this route at this class
    4  every eligible chamber was tried and failed

  There is no fall-through to Claude. A dead pool has to be visible; a silent
  Claude fallback would erase the saving and hide the outage at the same time.

.EXAMPLE
  ./bin/revolver/revolver.ps1 -Route rev-classify -Workload 'clipper:triage' -Prompt $text
  ./bin/revolver/revolver.ps1 -Status
  ./bin/revolver/revolver.ps1 -Doctor
#>
[CmdletBinding(DefaultParameterSetName = 'Fire')]
param(
    [Parameter(ParameterSetName = 'Fire')][string]$Route,
    [Parameter(ParameterSetName = 'Fire')][string]$Workload = 'ad-hoc',
    [Parameter(ParameterSetName = 'Fire')][string]$Prompt,
    [Parameter(ParameterSetName = 'Fire')][string]$PromptFile,
    [Parameter(ParameterSetName = 'Fire')][string]$System,
    [Parameter(ParameterSetName = 'Fire')][ValidateSet('A','B','C')][string]$Class = 'B',
    [Parameter(ParameterSetName = 'Fire')][int]$MaxTokens = 0,
    [Parameter(ParameterSetName = 'Fire')][string[]]$Allow = @(),
    [Parameter(ParameterSetName = 'Fire')][switch]$Json,

    [Parameter(ParameterSetName = 'Status')][switch]$Status,
    [Parameter(ParameterSetName = 'Doctor')][switch]$Doctor,
    [Parameter(ParameterSetName = 'Ledger')][switch]$Ledger,
    [Parameter(ParameterSetName = 'Ledger')][int]$Days = 30
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Continue'

$RepoRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$Cli = Join-Path $RepoRoot 'bin\revolver\cli.mjs'
if (-not (Test-Path $Cli)) { Write-Error "revolver CLI not found at $Cli"; exit 1 }

# Not named $args: that is an automatic variable in PowerShell and splatting it
# with @ does not behave like a real array.
$cliList = New-Object System.Collections.Generic.List[string]
$cliList.Add($Cli)

switch ($PSCmdlet.ParameterSetName) {
    'Status' { $cliList.Add('status') }
    'Doctor' { $cliList.Add('doctor') }
    'Ledger' { $cliList.Add('ledger'); $cliList.Add('--days'); $cliList.Add("$Days") }
    'Fire' {
        if (-not $Route) { Write-Error "-Route is required"; exit 1 }
        $cliList.Add('fire')
        $cliList.Add('--route');    $cliList.Add($Route)
        $cliList.Add('--workload'); $cliList.Add($Workload)
        $cliList.Add('--class');    $cliList.Add($Class)
        if ($MaxTokens -gt 0) { $cliList.Add('--max-tokens'); $cliList.Add("$MaxTokens") }
        if ($System)          { $cliList.Add('--system');     $cliList.Add($System) }
        if ($Allow.Count)     { $cliList.Add('--allow');      $cliList.Add(($Allow -join ',')) }
        if ($PromptFile)      { $cliList.Add('--prompt-file'); $cliList.Add($PromptFile) }
        elseif ($Prompt)      { $cliList.Add('--prompt');      $cliList.Add($Prompt) }
        else { Write-Error "-Prompt or -PromptFile is required"; exit 1 }
    }
}
if ($Json) { $cliList.Add('--json') }

$cliArgs = $cliList.ToArray()
& node @cliArgs
exit $LASTEXITCODE
