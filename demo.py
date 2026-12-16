import json
from umbrella import report
d = json.load(open("data/household.json"))
r = report(d["household"], d["policies"])
print(f"Estimated exposure: ${r['estimated_exposure']:,}")
print(f"Suggested umbrella: ${r['recommended_umbrella']:,}")
print("\nUnderlying policies to raise before an umbrella can be bound:")
for g in r["underlying_gaps"]:
    print(f"  {g['item']:22} have ${g['have']:>9,}  need ${g['need']:>9,}")
print("\nReady to bind:", r["ready_to_bind"])
