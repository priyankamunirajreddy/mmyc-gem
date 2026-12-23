"""Toolchain for the Madurella mycetomatis genome-scale metabolic model.

Modules
-------
annotation   Parse eggNOG-mapper output and NCBI protein FASTA into an EC table
audit        Mass/charge balance, blocked reactions, dead ends, loops
media        Medium definitions and application to a model
biomass      Biomass reaction construction and coefficient sensitivity
essentiality Single/double deletion scans, FVA, human-orthologue filtering

Nothing here is specific to a finished model: every function takes a cobra
Model, so the whole chain can be tested on any model (see scripts/run_demo.py).
"""

__version__ = "0.1.0"
