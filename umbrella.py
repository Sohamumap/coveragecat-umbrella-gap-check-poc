"""Umbrella insurance gap check: recommend an umbrella limit from a household's exposure and
check that the underlying auto and home policies meet the minimums umbrella carriers require.
All rules and numbers are illustrative, not a quote or advice."""

UNDERLYING_MIN = {  # typical carrier requirements before they will write an umbrella (illustrative)
    "auto_bi_per_person": 250_000, "auto_bi_per_accident": 500_000, "auto_pd": 100_000,
    "home_liability": 300_000,
}
RISK_FACTORS = {"teen_driver": 1_000_000, "pool": 500_000, "trampoline": 500_000, "dog": 250_000,
                "rental_property": 500_000, "boat": 500_000, "public_profile": 1_000_000}


def recommend_limit(household):
    exposure = household.get("net_worth", 0) + 5 * household.get("annual_income", 0)
    exposure += sum(v for k, v in RISK_FACTORS.items() if household.get(k))
    limit = 1_000_000
    while limit < exposure and limit < 10_000_000:
        limit += 1_000_000
    return limit, exposure


def underlying_gaps(policies, mins=UNDERLYING_MIN):
    gaps = []
    auto, home = policies.get("auto", {}), policies.get("home", {})
    for key, have in [("auto_bi_per_person", auto.get("bi_per_person", 0)), ("auto_bi_per_accident", auto.get("bi_per_accident", 0)),
                      ("auto_pd", auto.get("pd", 0)), ("home_liability", home.get("liability", 0))]:
        if have < mins[key]:
            gaps.append({"item": key, "have": have, "need": mins[key]})
    for v in policies.get("other_vehicles", []):
        if v.get("liability", 0) < 300_000:
            gaps.append({"item": f"{v['type']} liability", "have": v.get("liability", 0), "need": 300_000})
    return gaps


def report(household, policies):
    limit, exposure = recommend_limit(household)
    g = underlying_gaps(policies)
    return {"recommended_umbrella": limit, "estimated_exposure": exposure, "underlying_gaps": g,
            "ready_to_bind": not g}
