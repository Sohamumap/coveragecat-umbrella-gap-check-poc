from umbrella import recommend_limit, underlying_gaps, report
GOOD = {"auto": {"bi_per_person": 250000, "bi_per_accident": 500000, "pd": 100000}, "home": {"liability": 300000}}

def test_minimum_one_million():
    assert recommend_limit({"net_worth": 0})[0] == 1_000_000

def test_risk_raises_limit():
    assert recommend_limit({"net_worth": 900000, "teen_driver": True})[0] == 2_000_000

def test_cap():
    assert recommend_limit({"net_worth": 10**9})[0] == 10_000_000

def test_no_gaps_when_minimums_met():
    assert underlying_gaps(GOOD) == [] and report({}, GOOD)["ready_to_bind"]

def test_gaps_found():
    g = underlying_gaps({"auto": {"bi_per_person": 100000, "bi_per_accident": 300000, "pd": 100000}, "home": {"liability": 100000}})
    assert {x["item"] for x in g} == {"auto_bi_per_person", "auto_bi_per_accident", "home_liability"}
