"""Biomass reaction and coefficient sensitivity — Phase 3 task 3.1, Phase 4 task 4.3.

The biomass reaction is the weakest point of a model built for an organism
with little measured composition data, and it is the first thing a referee
checks. The approach taken here:

1. Every coefficient carries a ``source`` string. Three values are allowed:
   ``measured`` (from a publication on this organism), ``related`` (taken from
   a curated model of a related fungus), ``assumed`` (neither).
2. Before submission, ``composition_report`` prints how much of the biomass is
   each kind. That table goes in the manuscript.
3. ``sensitivity_scan`` perturbs the coefficients and re-runs essentiality, so
   the paper can state which predictions survive the uncertainty and which do
   not. Predictions that flip under a modest perturbation are reported as
   uncertain rather than quietly dropped.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field

import cobra


@dataclass
class BiomassComponent:
    metabolite_id: str
    coefficient: float           # negative = consumed, positive = produced
    source: str                  # "measured" | "related" | "assumed"
    note: str = ""

    def __post_init__(self):
        if self.source not in ("measured", "related", "assumed"):
            raise ValueError(
                f"source must be measured/related/assumed, got {self.source!r}"
            )


@dataclass
class BiomassDefinition:
    components: list[BiomassComponent] = field(default_factory=list)
    reaction_id: str = "BIOMASS_Mmyc"
    name: str = "Madurella mycetomatis biomass objective function"

    def add(self, metabolite_id: str, coefficient: float, source: str,
            note: str = "") -> "BiomassDefinition":
        self.components.append(
            BiomassComponent(metabolite_id, coefficient, source, note))
        return self

    def build(self, model: cobra.Model, set_objective: bool = True) -> cobra.Reaction:
        """Add the biomass reaction to a model and optionally make it the objective."""
        missing = [c.metabolite_id for c in self.components
                   if c.metabolite_id not in model.metabolites]
        if missing:
            raise KeyError("Metabolites not in model: " + ", ".join(sorted(missing)))
        rxn = cobra.Reaction(self.reaction_id, name=self.name,
                             lower_bound=0.0, upper_bound=1000.0)
        model.add_reactions([rxn])
        rxn.add_metabolites({
            model.metabolites.get_by_id(c.metabolite_id): c.coefficient
            for c in self.components
        })
        if set_objective:
            model.objective = rxn.id
        return rxn

    def composition_report(self) -> dict:
        """How much of the biomass rests on evidence versus assumption."""
        totals = {"measured": 0.0, "related": 0.0, "assumed": 0.0}
        counts = {"measured": 0, "related": 0, "assumed": 0}
        for c in self.components:
            totals[c.source] += abs(c.coefficient)
            counts[c.source] += 1
        grand = sum(totals.values()) or 1.0
        return {
            "n_components": len(self.components),
            "counts": counts,
            "mass_fraction": {k: round(v / grand, 4) for k, v in totals.items()},
            "assumed_components": [c.metabolite_id for c in self.components
                                   if c.source == "assumed"],
        }


def perturb(definition: BiomassDefinition, fraction: float = 0.2,
            seed: int | None = None,
            only_sources: tuple[str, ...] = ("assumed", "related")
            ) -> BiomassDefinition:
    """Return a copy with coefficients randomly scaled within +/- ``fraction``.

    By default only the coefficients that are not measured are perturbed,
    which is the honest test: measured values are known, the others are not.
    """
    rng = random.Random(seed)
    out = BiomassDefinition(reaction_id=definition.reaction_id, name=definition.name)
    for c in definition.components:
        coef = c.coefficient
        if c.source in only_sources:
            coef = coef * (1.0 + rng.uniform(-fraction, fraction))
        out.add(c.metabolite_id, coef, c.source, c.note)
    return out


def sensitivity_scan(model: cobra.Model, definition: BiomassDefinition,
                     essential_genes_fn, n_samples: int = 20,
                     fraction: float = 0.2, seed: int = 0) -> dict:
    """How stable are essentiality calls under biomass uncertainty?

    ``essential_genes_fn(model) -> set[str]`` is injected so this works with
    whatever essentiality definition the project settles on.

    Returns, for each gene ever called essential, the fraction of perturbed
    biomass versions in which it was essential. Genes at 1.0 are robust; genes
    in between are the ones the manuscript must flag.
    """
    counts: dict[str, int] = {}
    for i in range(n_samples):
        perturbed = perturb(definition, fraction=fraction, seed=seed + i)
        # A copy, not a context manager: removing and re-adding a reaction
        # inside `with model` leaves the solver with a duplicate variable on
        # exit (optlang ContainerAlreadyContains).
        m = model.copy()
        if definition.reaction_id in m.reactions:
            m.remove_reactions([m.reactions.get_by_id(definition.reaction_id)])
        perturbed.build(m, set_objective=True)
        for gene in essential_genes_fn(m):
            counts[gene] = counts.get(gene, 0) + 1
    return {
        "n_samples": n_samples,
        "perturbation_fraction": fraction,
        "robust_genes": sorted(g for g, c in counts.items() if c == n_samples),
        "fragile_genes": {g: round(c / n_samples, 3)
                          for g, c in sorted(counts.items()) if c < n_samples},
    }
