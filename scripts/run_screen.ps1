<#
  Full-library virtual screen. Needs ONLY vina.exe - no Python, no conda.
  Written for Windows PowerShell 5.1.

  SETUP
    Expand-Archive -Path .\ligands_full.zip -DestinationPath .\lig_all
    (vina.exe must be in this folder)

  RUN
    .\scripts\run_screen.ps1 -Target icl
    .\scripts\run_screen.ps1 -Target metE

  Ctrl+C any time; re-run to continue. Scores append to results\full_<target>.tsv
#>
param(
  [Parameter(Mandatory=$true)][ValidateSet('icl','metE')][string]$Target,
  [int]$Exhaustiveness = 4,
  [int]$Cpu = 0,
  [string]$Vina = '.\vina.exe',
  [string]$LigDir = '.\lig_all'
)

Set-Location (Split-Path -Parent $PSScriptRoot)

if (-not (Test-Path $Vina))   { Write-Host "ERROR: vina.exe not found at $Vina"; exit 1 }
if (-not (Test-Path $LigDir)) { Write-Host "ERROR: $LigDir not found - unzip ligands_full.zip there first"; exit 1 }

$receptors = @{ 'icl' = 'structures\icl_A0A175VZY6.pdbqt'; 'metE' = 'structures\metE_A0A175VRB1.pdbqt' }
$boxKeys   = @{ 'icl' = 'icl_A0A175VZY6';                  'metE' = 'metE_A0A175VRB1' }
$receptor  = $receptors[$Target]
if (-not (Test-Path $receptor)) { Write-Host "ERROR: receptor $receptor not found"; exit 1 }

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

$runLock = "results\.$Target.running"
if (Test-Path $runLock) {
  $age = (Get-Date) - (Get-Item $runLock).LastWriteTime
  if ($age.TotalMinutes -lt 10) {
    Write-Host ''
    Write-Host "ERROR: another copy of this screen appears to be running (started $([int]$age.TotalMinutes) min ago)."
    Write-Host 'Close the other window first, or delete this file if you are sure it is stale:'
    Write-Host "   $runLock"
    exit 1
  }
}
Set-Content -Path $runLock -Value (Get-Date).ToString('o')

$vinaFull = (Resolve-Path $Vina).Path
$recFull  = (Resolve-Path $receptor).Path
# unique per process, so a second copy of this script cannot collide
$tag      = "{0}_{1}" -f $PID, (Get-Random)
$tmpOut   = Join-Path $env:TEMP ("mmycgem_pose_{0}.pdbqt" -f $tag)
$tmpLog   = Join-Path $env:TEMP ("mmycgem_vina_{0}.log"   -f $tag)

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
Write-Host 'Ctrl+C is safe - re-run to continue.'
Write-Host ''

function Invoke-Dock([string]$ligPath) {
  # run through cmd.exe so PowerShell never sees Vina's stderr as an error record
  $cmd = '"{0}" --receptor "{1}" --ligand "{2}" --center_x {3} --center_y {4} --center_z {5} --size_x {6} --size_y {7} --size_z {8} --exhaustiveness {9} --cpu {10} --num_modes 1 --seed 42 --out "{11}" > "{12}" 2>&1' -f `
    $vinaFull, $recFull, $ligPath, $cx, $cy, $cz, $sx, $sy, $sz, $Exhaustiveness, $Cpu, $tmpOut, $tmpLog
  & cmd.exe /c $cmd | Out-Null
  if (-not (Test-Path $tmpLog)) { return $null }
  foreach ($line in (Get-Content $tmpLog)) {
    $parts = @(($line -split '\s+') | Where-Object { $_ -ne '' })
    if ($parts.Count -ge 2 -and $parts[0] -eq '1') {
      $v = 0.0
      if ([double]::TryParse($parts[1], [ref]$v)) { return $parts[1] }
    }
  }
  return $null
}

# --- self test on the first ligand: fail loudly rather than silently ---
if ($ligs.Count -gt 0) {
  Write-Host 'checking the first compound...'
  $probe = Invoke-Dock $ligs[0].FullName
  if (-not $probe) {
    Write-Host ''
    Write-Host 'ERROR: Vina produced no score for the first compound. Its output was:'
    Write-Host '--------------------------------------------------------------'
    if (Test-Path $tmpLog) { Get-Content $tmpLog | Select-Object -First 30 | ForEach-Object { Write-Host $_ } }
    else { Write-Host '(no output file was created at all)' }
    Write-Host '--------------------------------------------------------------'
    Write-Host 'Nothing was written. Send the lines above and I will fix it.'
    exit 1
  }
  Add-Content -Path $out -Value ("{0}`t{1}" -f $ligs[0].BaseName, $probe)
  Write-Host ("  ok - {0} scored {1} kcal/mol" -f $ligs[0].BaseName, $probe)
  Write-Host ''
  $ligs = @($ligs | Select-Object -Skip 1)
}

$sw = [Diagnostics.Stopwatch]::StartNew()
$n = 0; $ok = 0
foreach ($lig in $ligs) {
  $score = Invoke-Dock $lig.FullName
  if ($score) { Add-Content -Path $out -Value ("{0}`t{1}" -f $lig.BaseName, $score); $ok++ }
  $n++
  if ($n % 25 -eq 0) {
    $perLig = $sw.Elapsed.TotalSeconds / $n
    $left   = [math]::Round($perLig * ($ligs.Count - $n) / 60)
    Write-Host ("   {0}/{1}   scored {2}   {3:N1} min elapsed, {4:N1} s/ligand, about {5} min left" -f `
                $n, $ligs.Count, $ok, $sw.Elapsed.TotalMinutes, $perLig, $left)
    Set-Content -Path $runLock -Value (Get-Date).ToString('o')
  }
}

$sw.Stop()
$total = @(Get-Content $out).Count
Write-Host ''
Write-Host ("finished: {0} scores in {1}  ({2:N1} min)" -f $total, $out, $sw.Elapsed.TotalMinutes)
Remove-Item -Path $runLock -ErrorAction SilentlyContinue
Remove-Item -Path $tmpOut, $tmpLog -ErrorAction SilentlyContinue
