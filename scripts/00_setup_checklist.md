# Phase 0 checklist — what you run

Work through these in order. Tick each off in `docs/phase-plan.md` as you go.

## 1. Create the environment

In Anaconda Prompt or PowerShell, from the repository folder:

```powershell
conda env create -f environment.yml
conda activate mmyc-gem
python -c "import cobra; print('cobra', cobra.__version__)"
memote --help
```

If `conda env create` fails on disk space, run `conda clean --all -y` first.

## 2. Download the genome and proteome

From NCBI Datasets, search *Madurella mycetomatis*, choose the assembly you
will build on, and download:

- genomic FASTA
- protein FASTA
- GFF annotation

Save them unmodified into `data/raw/`.

Then record the accession, version, download date and checksums in
`docs/provenance.md`:

```powershell
Get-FileHash .\data\raw\* -Algorithm SHA256
```

Choose the assembly with the highest completeness, not simply the newest. If
more than one looks usable, record both in `docs/provenance.md` and note which
you chose and why.

## 3. Initialise version control

```powershell
git init
git add .
git commit -m "Phase 0: repository skeleton, novelty check, plan"
```

Then create an empty repository on GitHub under your own account and push:

```powershell
git remote add origin https://github.com/priyankamunirajreddy/mmyc-gem.git
git branch -M main
git push -u origin main
```

Keep it public from the start. A dated public commit history is itself evidence
of when you began, which matters if anyone else publishes a model of this
organism while you work.

## 4. Report back

Once `data/raw/` holds the files and `docs/provenance.md` names the accession,
the Phase 1 annotation pipeline can be built around that exact assembly.

## Gate for Phase 0

- [ ] `import cobra` works
- [ ] Genome, proteome and GFF in `data/raw/`
- [ ] Accession, version, date and checksums recorded in `docs/provenance.md`
- [ ] Repository pushed to GitHub
