import cobra, warnings, libsbml
warnings.filterwarnings("ignore")
m = cobra.io.read_sbml_model("model_iMM1140.xml")
cobra.io.write_sbml_model(m, "/tmp/stage.xml")
d = libsbml.readSBML("/tmp/stage.xml")
mdl = d.getModel()

def ud(mid, units):
    u = mdl.createUnitDefinition(); u.setId(mid)
    for kind, exp, scale, mult in units:
        x = u.createUnit(); x.setKind(kind); x.setExponent(exp); x.setScale(scale); x.setMultiplier(mult)

# mmol_per_gDW_per_hr already written by cobrapy
ud("volume_litre",        [(libsbml.UNIT_KIND_LITRE,1,0,1)])
ud("dimensionless_unit",  [(libsbml.UNIT_KIND_DIMENSIONLESS,1,0,1)])
ud("mmol",                [(libsbml.UNIT_KIND_MOLE,1,-3,1)])
ud("hour",                [(libsbml.UNIT_KIND_SECOND,1,0,3600)])

mdl.setSubstanceUnits("mmol"); mdl.setTimeUnits("hour")
mdl.setVolumeUnits("volume_litre"); mdl.setExtentUnits("mmol")
if not mdl.isSetMetaId(): mdl.setMetaId("meta_" + mdl.getId())

for i in range(mdl.getNumCompartments()):
    c = mdl.getCompartment(i)
    c.setSize(1); c.setUnits("volume_litre"); c.setConstant(True); c.setSpatialDimensions(3)
for i in range(mdl.getNumParameters()):
    p = mdl.getParameter(i)
    if not p.isSetUnits(): p.setUnits("mmol_per_gDW_per_hr")
for i in range(mdl.getNumSpecies()):
    s = mdl.getSpecies(i)
    if not s.isSetSubstanceUnits(): s.setSubstanceUnits("mmol")
    s.setHasOnlySubstanceUnits(False)
    if not s.isSetInitialAmount(): s.setInitialAmount(0)

libsbml.writeSBMLToFile(d, "model_iMM1140_biomodels.xml")
d2 = libsbml.readSBML("model_iMM1140_biomodels.xml"); d2.checkConsistency()
from collections import Counter
sev = Counter()
for i in range(d2.getNumErrors()):
    sev[d2.getError(i).getSeverityAsString()] += 1
print("libSBML consistency:", dict(sev) or "0 errors, 0 warnings")
for i in range(min(d2.getNumErrors(), 8)):
    e = d2.getError(i)
    print(f"   {e.getSeverityAsString()} [{e.getErrorId()}] {e.getShortMessage()[:88]}")
chk = cobra.io.read_sbml_model("model_iMM1140_biomodels.xml")
print(f"round-trip: {len(chk.reactions)} rxn | {len(chk.metabolites)} met | {len(chk.genes)} genes | growth {chk.slim_optimize():.4f}")
