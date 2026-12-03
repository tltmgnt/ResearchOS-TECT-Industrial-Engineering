# Water-air multiscale research: evidence-first scope

This module separates equilibrium acoustic stiffness, mechanical fragmentation, cavitation, and chemical observations. It checks the small-signal adiabatic relation c² = K_s / density for measurements at the same state. SI units are kg/m³, m/s and Pa. The user supplies the relative tolerance; it is not an instrument uncertainty model. Bulk translation, heating, phase change and bond dissociation are distinct.

## Run
```sh
python -m unittest discover -s tests -p test_water_air_review.py -v
```

```python
from researchos.water_air_review import acoustic_check, review_observations
print(acoustic_check(1000, 1500, 2.25e9, .01))  # synthetic identity check
print(review_observations([]))  # all domains missing
```

The optional register_review(store, acoustic, observations) adapter registers an unverified claim and zero-weight provenance entries in the existing TECT store. It never records a reviewer PASS or promotes the claim. Reviewers must inspect original sources and uncertainty independently. Shared declared source groups are deduplicated within each domain, not authenticated. No real measurements are bundled.

## Boundaries and next evidence gates

- Acoustic consistency: state-matched density, sound speed and adiabatic modulus with traceable uncertainty.
- Fragmentation: independently reviewed imaging evidence; mechanical breakup is not molecular dissociation.
- Cavitation: independent phase observations; visual bubbles alone do not establish chemical change.
- Chemistry: independently reviewed analytical observations and controls, with explicit alternative explanations.

This is a passive scientific review module, not a CFD, reactive chemistry, atomistic, shock or cavitation solver. It does not predict chemical species, yields, extreme-flow operating parameters or equipment behavior. Neither a synthetic software test nor a PASS on the acoustic identity establishes empirical validity. No deployment authority is granted.
