"""Medium definitions — Phase 3 task 3.3.

Two media are needed, because essentiality is condition-dependent and a target
that is only essential in a rich medium is not a target.

* ``rich``  — permissive; used for gap-filling and for checking that the model
  can grow at all.
* ``grain`` — nutrient-limited, representing the environment inside the
  mycetoma grain: restricted free amino acids, limited iron, and a carbon
  source rather than a buffet.

The composition below is a SCAFFOLD, not a measured medium. Each entry must be
replaced with a source before the model is published, and the source recorded
here in the ``source`` field. Anything still marked "assumed" at submission
time must be declared as an assumption in the manuscript.
"""

from __future__ import annotations

import cobra


#: Exchange metabolite ids differ by namespace (BiGG, ModelSEED, KEGG). Fill
#: this in once the draft model's namespace is known, then the helpers below
#: work unchanged.
NAMESPACE_HINT = "modelseed"  # set to the namespace of the KBase draft

RICH_MEDIUM: dict[str, dict] = {
    # exchange_id: {"uptake": mmol/gDW/h, "source": why this bound}
    # Example rows; replace ids with the draft model's own exchange ids.
    # "EX_cpd00027_e0": {"uptake": 10.0, "source": "assumed: glucose, standard FBA default"},
    # "EX_cpd00007_e0": {"uptake": 1000.0, "source": "assumed: aerobic, oxygen unlimited"},
}

GRAIN_MEDIUM: dict[str, dict] = {
    # Restricted version of the above. Keep the same keys; lower the bounds.
}


def apply_medium(model: cobra.Model, medium: dict[str, dict],
                 close_others: bool = True) -> cobra.Model:
    """Set exchange bounds from a medium definition.

    With ``close_others`` the model may take up only what the medium names,
    which is the point: an open exchange the medium never mentions is a silent
    nutrient source and the commonest way a model grows for the wrong reason.
    """
    if close_others:
        for rxn in model.reactions:
            if rxn.boundary:
                rxn.lower_bound = 0.0
    missing = []
    for ex_id, spec in medium.items():
        if ex_id not in model.reactions:
            missing.append(ex_id)
            continue
        model.reactions.get_by_id(ex_id).lower_bound = -abs(float(spec["uptake"]))
    if missing:
        raise KeyError(
            "Exchange reactions not in model: " + ", ".join(sorted(missing))
            + ". Check the namespace of the draft model against NAMESPACE_HINT."
        )
    return model


def undocumented_entries(medium: dict[str, dict]) -> list[str]:
    """Entries whose source still says 'assumed' — the manuscript checklist."""
    return [k for k, v in medium.items()
            if str(v.get("source", "")).strip().lower().startswith("assumed")]


def open_exchanges(model: cobra.Model) -> list[str]:
    """Exchanges currently allowing uptake — audit before trusting growth."""
    return sorted(r.id for r in model.reactions if r.boundary and r.lower_bound < 0)
