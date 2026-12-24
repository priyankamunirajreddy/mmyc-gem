# Running the full screen on your laptop — no Python needed

Your machine has Python 2.7 and no conda, and the ligand-preparation libraries
need Python 3.9+. So the ligands were prepared for you instead. **You need one
executable and nothing else.**

## What you have

| | |
|---|---|
| `ligands_full.zip` | 1,495 prepared ligands, ready to dock |
| `structures/icl_A0A175VZY6.pdbqt` | isocitrate lyase receptor, pockets already defined |
| `structures/metE_A0A175VRB1.pdbqt` | methionine synthase receptor |
| `scripts/run_screen.ps1` | the runner, written for Windows PowerShell 5.1 |

The library started at 2,352 approved drugs. 856 could not be prepared, almost
all metal complexes (calcium, zinc, strontium, barium, radium, silver,
arsenic) that AutoDock Vina's force field cannot represent. Caspofungin was
also dropped: 47 rotatable bonds exceeds Vina's 32-torsion limit. **1,495 is
the screenable library, about six times the 243 screened in the paper.**

## Setup — two steps

**1. Unzip the ligands.** In the repository folder:

```powershell
Expand-Archive -Path .\ligands_full.zip -DestinationPath .\lig_all
```

**2. Get Vina.** Download `vina_1.2.5_win.exe` from
https://github.com/ccsb-scripps/AutoDock-Vina/releases — rename it to
`vina.exe` and put it in the repository folder beside `README.md`.

That is the whole setup. No installs.

## Run

```powershell
.\scripts\run_screen.ps1 -Target icl
```

and when that finishes, if you want the second target:

```powershell
.\scripts\run_screen.ps1 -Target metE
```

It prints progress every 25 compounds with the time remaining. **Press Ctrl+C
whenever you want** — scores are appended to `results\full_icl.tsv` as they are
produced, and re-running the same command continues from where it stopped.

Expect roughly 3 to 5 hours per target on 8 threads. Leave it running
overnight.

If PowerShell refuses to run the script, allow it for that session only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## When it finishes

Send me `results\full_icl.tsv` and I will run the proper analysis —
size-corrected ranking, ligand efficiency and the selectivity comparison.

**Do not rank on raw score alone.** `docs/virtual-screening.md` explains why:
raw score and ligand efficiency ordered the earlier library in opposite
directions, and the top of a raw-score list is not the top of a real one.

## What to expect, honestly

A larger library improves the odds of turning something up, and it costs you
one overnight run, so it is worth doing.

But it does not address why the first screen found nothing. Those reasons were
the scoring function, a single rigid receptor, and a methionine synthase pocket
that gives all five azoles better scores than anything gets against isocitrate
lyase — despite azoles acting on CYP51, not on either of these enzymes. None of
that is fixed by adding compounds.

So treat whatever comes out as something to check, not as a hit.
