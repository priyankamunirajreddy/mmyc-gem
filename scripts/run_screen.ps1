<#
  Full-library virtual screen for the M. mycetomatis targets.
  Needs ONLY vina.exe - no Python, no conda. Works on Windows PowerShell 5.1.

  SETUP
    1. Unzip ligands_full.zip into a folder named lig_all inside this repository
    2. Get vina_1.2.5_win.exe from
         https://github.com/ccsb-scripps/AutoDock-Vina/releases
       rename it to vina.exe and put it in this repository folder

  RUN
    .\scripts\run_screen.ps1 -Target icl
    .\scripts\run_screen.ps1 -Target metE

  Press Ctrl+C whenever you like. Re-run the same command and it carries on
  from where it stopped; scores append to results\full_<target>.tsv.
#>
param(
  [Parameter(Mandatory=$true)][ValidateSet('icl','metE')][string]$Target,
  [int]$Exhaustiveness = 4,
  [int]$Cpu = 0,
  [string]$Vina = '.\vina.exe',
  [string]$LigDir = '.\lig_all'
)

$ErrorActionPreference = 'Stop'
Set-Location (Split-Path -Parent $PSScriptRoot)

if (-not (Test-Path $Vina))   { throw "vina.exe not found at $Vina" }
if (-not (Test-Path $LigDir)) { throw "Ligand folder $LigDir not found - unzip ligands_full.zip there first" }

$receptors = @{ 'icl' = 'structures\icl_A0A175VZY6.pdbqt'; 'metE' = 'structures\metE_A0A175VRB1.pdbqt' }
$boxKeys   = @{ 'icl' = 'icl_A0A175VZY6';                  'metE' = 'metE_A0A175VRB1' }
$receptor  = $receptors[$Target]
if (-not (Test-Path $receptor)) { throw "Receptor $receptor not found" }

$boxes = Get-Content 'model\docking_boxes.json' -Raw | ConvertFrom-Json
$box   = $boxes.($boxKeys[$Target])
$cx = $box.center[0]; $cy = $box.center[1]; $cz = $box.center[2]
$sx = $box.size[0];   $sy = $box.size[1];   $sz = $box.size[2]

if ($Cpu -le 0) { $Cpu = [Environment]::ProcessorCount }

New-Item -ItemType Directory -Force -Path 'results' | Out-Null
$out = "results\full_$Target.tsv"
if (-not (Test-Path $out)) { New-Item -ItemType File -Path $out | Out-Null }

$done = @{}
foreach ($line in (Get-Content $out)) {
  if ($line -match '^(\S+)\s') { $done[$Matches[1]] = $true }
}

$ligs = @(Get-ChildItem $LigDir -Filter *.pdbqt | Where-Object { -not $done.ContainsKey($_.BaseName) })

Write-Host ''
Write-Host "target         : $Target"
Write-Host "receptor       : $receptor"
Write-Host "box centre     : $cx $cy $cz"
Write-Host "box size       : $sx $sy $sz"
Write-Host "exhaustiveness : $Exhaustiveness"
Write-Host "CPU threads    : $Cpu"
Write-Host "to dock        : $($ligs.Count)   (already done: $($done.Count))"
Write-Host "output         : $out"
Write-Host ''
Write-Host 'Safe to stop with Ctrl+C - re-run to continue.'
Write-Host ''

$sw = [Diagnostics.Stopwatch]::StartNew()
$n = 0
foreach ($lig in $ligs) {
  $id = $lig.BaseName
  $vinaArgs = @(
    '--receptor', $receptor, '--ligand', $lig.FullName,
    '--center_x', $cx, '--center_y', $cy, '--center_z', $cz,
    '--size_x',  $sx, '--size_y',  $sy, '--size_z',  $sz,
    '--exhaustiveness', $Exhaustiveness, '--cpu', $Cpu,
    '--num_modes', '1', '--seed', '42', '--out', 'NUL'
  )
  $score = $null
  try {
    $output = & $Vina @vinaArgs 2>$null
    foreach ($line in $output) {
      $parts = @(($line -split '\s+') | Where-Object { $_ -ne '' })
      if ($parts.Count -ge 2 -and $parts[0] -eq '1') { $score = $parts[1]; break }
    }
  } catch { }
  if ($score) { Add-Content -Path $out -Value ("{0}`t{1}" -f $id, $score) }
  $n++
  if ($n % 25 -eq 0) {
    $perLig = $sw.Elapsed.TotalSeconds / $n
    $left   = [math]::Round($perLig * ($ligs.Count - $n) / 60)
    Write-Host ("   {0}/{1}   {2:N1} min elapsed, {3:N1} s per ligand, about {4} min left" -f `
                $n, $ligs.Count, $sw.Elapsed.TotalMinutes, $perLig, $left)
  }
}

$sw.Stop()
$total = @(Get-Content $out).Count
Write-Host ''
Write-Host ("finished: {0} scores in {1}  ({2:N1} min)" -f $total, $out, $sw.Elapsed.TotalMinutes)
