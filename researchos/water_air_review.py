"""Passive water/air research evidence checks, not a flow or chemistry solver."""
from math import isfinite, sqrt

DOMAINS = ("compressibility", "fragmentation", "cavitation", "chemistry")
UNITS = {"density": "kg/m3", "sound_speed": "m/s", "bulk_modulus": "Pa"}

def positive(value, name):
    if isinstance(value, bool) or not isinstance(value, (float, int)):
        raise ValueError(f"{name}: expected number")
    try:
        value = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name}: out of range") from exc
    if not isfinite(value) or value <= 0:
        raise ValueError(f"{name}: expected finite positive number")
    return value

def acoustic_check(density, sound_speed, bulk_modulus, relative_tolerance):
    """Check the small-signal adiabatic identity c^2 = K_s/rho.

    Supply measurements from the same equilibrium state. This is a consistency
    check, not independent validation or a finite-amplitude equation of state.
    """
    rho = positive(density, "density")
    c = positive(sound_speed, "sound_speed")
    k = positive(bulk_modulus, "bulk_modulus")
    tol = positive(relative_tolerance, "relative_tolerance")
    if tol >= 1:
        raise ValueError("relative_tolerance must be less than one")
    predicted = sqrt(k) / sqrt(rho)
    error = abs(predicted / c - 1)
    if not isfinite(error) or not isfinite(predicted) or predicted <= 0:
        raise ValueError("unrepresentable acoustic calculation")
    return {"status": "PASS" if error <= tol else "FAIL",
            "predicted_sound_speed_m_s": predicted,
            "relative_error": error, "relative_tolerance": tol,
            "scope": "small-signal acoustic consistency only",
            "experimental_validation_established": False}

def review_observations(records):
    """Inventory supplied evidence without asserting causality or independence.

    Each record is a mapping of domain, source, method and source_group.
    Values are provenance strings, not simulated or authenticated measurements.
    """
    if not isinstance(records, list):
        raise ValueError("records must be a list")
    groups = {domain: set() for domain in DOMAINS}
    for record in records:
        if not isinstance(record, dict) or set(record) != {
            "domain", "source", "method", "source_group"
        }:
            raise ValueError("invalid observation fields")
        if any(not isinstance(v, str) or not v.strip() for v in record.values()):
            raise ValueError("observation fields must be nonempty strings")
        domain = record["domain"]
        if domain not in groups:
            raise ValueError("unknown observation domain")
        groups[domain].add(record["source_group"].strip())
    return {domain: {
        "status": "REVIEW_REQUIRED" if groups[domain] else "MISSING",
        "declared_source_groups": sorted(groups[domain]),
        "independent_validation_established": False,
    } for domain in DOMAINS}

def register_review(store, acoustic, observations):
    """Register unverified claims; never promote a claim or attest a check."""
    if set(observations) != set(DOMAINS):
        raise ValueError("expected all observation domains")
    claim = store.create(
        "Water-air observations require separate physical and chemical validation.",
        "Passive research evidence inventory; no causal inference.",
        "water-air-review", "researcher")
    for domain in DOMAINS:
        review = observations[domain]
        for group in review["declared_source_groups"]:
            store.mutate(claim["id"], "evidence", {
                "source": "User-declared observation inventory",
                "source_group": group,
                "method": "Unverified provenance inventory: " + domain,
                "result": "Requires independent review; no measured result asserted",
                "quality": 0, "reliability": 0, "independence": 0,
            }, "water-air-review", "researcher")
    return {"claim": store.assurance(claim["id"]),
            "acoustic_consistency": acoustic, "observations": observations,
            "scientific_validation_established": False}
