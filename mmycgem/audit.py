"""Model quality audits — Phase 3 tasks 3.5, 3.6, 3.7.

Every function takes a cobra Model and returns plain Python data, so results
can be written to ``results/`` as TSV or JSON and cited in the paper.
"""

from __future__ import annotations

from typing import Iterable

import cobra
from cobra.flux_analysis import find_blocked_reactions


EXCHANGE_PREFIXES = ("EX_", "DM_", "SK_")


def is_exchange_like(reaction: cobra.Reaction) -> bool:
    """Exchange, demand and sink reactions are unbalanced by construction."""
    return (
        reaction.id.startswith(EXCHANGE_PREFIXES)
        or reaction.boundary
        or len(reaction.metabolites) == 1
    )


def balance_report(model: cobra.Model) -> dict:
    """Mass- and charge-balance audit (task 3.5).

    Returns counts plus the offending reactions, split by cause, because the
    two causes need different fixes: a missing formula is an annotation
    problem, an imbalance is a stoichiometry problem.
    """
    unbalanced, missing_formula, missing_charge = [], [], []
    checked = 0
    for rxn in model.reactions:
        if is_exchange_like(rxn):
            continue
        checked += 1
        if any(m.formula in (None, "") for m in rxn.metabolites):
            missing_formula.append(rxn.id)
            continue
        if any(m.charge is None for m in rxn.metabolites):
            missing_charge.append(rxn.id)
        imbalance = rxn.check_mass_balance()
        if imbalance:
            unbalanced.append({"reaction": rxn.id,
                               "imbalance": {k: float(v) for k, v in imbalance.items()}})
    return {
        "reactions_checked": checked,
        "n_unbalanced": len(unbalanced),
        "n_missing_formula": len(missing_formula),
        "n_missing_charge": len(missing_charge),
        "unbalanced": unbalanced,
        "missing_formula": missing_formula,
        "missing_charge": missing_charge,
    }


def blocked_report(model: cobra.Model, open_exchanges: bool = False) -> dict:
    """Blocked reactions and dead-end metabolites (task 3.6).

    ``open_exchanges=True`` distinguishes reactions blocked by the medium from
    reactions blocked by the network itself — the second kind is the real gap.
    """
    blocked_in_medium = find_blocked_reactions(model, open_exchanges=False)
    blocked_in_network = find_blocked_reactions(model, open_exchanges=True)
    dead_ends = []
    for met in model.metabolites:
        producers = [r for r in met.reactions
                     if r.metabolites[met] > 0 or r.reversibility]
        consumers = [r for r in met.reactions
                     if r.metabolites[met] < 0 or r.reversibility]
        if not producers or not consumers:
            dead_ends.append(met.id)
    return {
        "n_blocked_in_medium": len(blocked_in_medium),
        "n_blocked_in_network": len(blocked_in_network),
        "blocked_in_network": sorted(blocked_in_network),
        "n_dead_end_metabolites": len(dead_ends),
        "dead_end_metabolites": sorted(dead_ends),
    }


def loop_report(model: cobra.Model, tolerance: float = 1e-6) -> dict:
    """Thermodynamically infeasible loops (task 3.7).

    Compares the ordinary FBA solution with a loopless one. A large drop means
    the ordinary solution was carrying flux round a loop, which inflates growth
    and can make a gene look non-essential when it is not.
    """
    with model:
        fba = model.optimize()
        fba_value = float(fba.objective_value) if fba.objective_value is not None else float("nan")
    try:
        with model:
            loopless = cobra.flux_analysis.loopless_solution(model)
            loopless_value = float(loopless.fluxes[model.objective.expression.free_symbols and
                                                   _objective_reaction_id(model)])
    except Exception as exc:  # pragma: no cover - solver-dependent
        return {"fba_objective": fba_value, "loopless_objective": None,
                "error": f"{type(exc).__name__}: {exc}"}
    drop = fba_value - loopless_value
    return {
        "fba_objective": fba_value,
        "loopless_objective": loopless_value,
        "absolute_drop": drop,
        "relative_drop": (drop / fba_value) if abs(fba_value) > tolerance else None,
        "loops_detected": bool(abs(drop) > tolerance),
    }


def _objective_reaction_id(model: cobra.Model) -> str:
    """Id of the single reaction carrying the objective."""
    for rxn in model.reactions:
        if rxn.objective_coefficient:
            return rxn.id
    raise ValueError("No reaction carries an objective coefficient.")


def model_summary(model: cobra.Model) -> dict:
    """Counts to record for every model version (task 2.4)."""
    compartments = sorted(model.compartments) if model.compartments else []
    return {
        "model_id": model.id,
        "reactions": len(model.reactions),
        "metabolites": len(model.metabolites),
        "genes": len(model.genes),
        "compartments": compartments,
        "exchanges": len([r for r in model.reactions if r.boundary]),
        "objective": str(model.objective.expression),
    }


def full_audit(model: cobra.Model) -> dict:
    """Everything above, for one call at the end of a curation round."""
    return {
        "summary": model_summary(model),
        "balance": balance_report(model),
        "blocked": blocked_report(model),
        "loops": loop_report(model),
    }
