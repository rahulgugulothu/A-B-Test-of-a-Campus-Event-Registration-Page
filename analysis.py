"""A/B analysis of experiment.csv, following analysis_plan.md. Standard library only."""
import csv
from math import ceil, sqrt
from statistics import NormalDist

ALPHA = 0.05
N = NormalDist()

def load(path="experiment.csv"):
    counts = {"A": [0, 0], "B": [0, 0]}  # [completions, visitors]
    seen = set()
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            vid, group, done = row["visitor_id"], row["group"], row["completed"]
            if vid in seen or group not in counts or done not in ("0", "1"):
                raise ValueError(f"Invalid or duplicate row: {row}")
            seen.add(vid)
            counts[group][0] += int(done)
            counts[group][1] += 1
    if min(n for _, n in counts.values()) < 100:
        raise ValueError("Each group needs at least 100 eligible visitors")
    return counts

def analyse(xa, na, xb, nb):
    pa, pb = xa / na, xb / nb
    diff = pb - pa
    pooled = (xa + xb) / (na + nb)
    z = diff / sqrt(pooled * (1 - pooled) * (1 / na + 1 / nb))
    p = 2 * (1 - N.cdf(abs(z)))
    half = N.inv_cdf(1 - ALPHA / 2) * sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)
    # Visitors per group for 80% power if the true rates equalled the observed ones
    need = ((N.inv_cdf(1 - ALPHA / 2) * sqrt(2 * pooled * (1 - pooled))
             + N.inv_cdf(0.8) * sqrt(pa * (1 - pa) + pb * (1 - pb))) / diff) ** 2
    return dict(pa=pa, pb=pb, diff=diff, rel=diff / pa, z=z, p=p,
                low=diff - half, high=diff + half, need=ceil(need))

if __name__ == "__main__":
    c = load()
    r = analyse(*c["A"], *c["B"])
    for g in "AB":
        print(f"Version {g}: {c[g][0]}/{c[g][1]} = {c[g][0] / c[g][1]:.1%}")
    print(f"Absolute improvement: {r['diff'] * 100:+.1f} percentage points")
    print(f"Relative improvement: {r['rel']:+.1%}")
    print(f"z = {r['z']:.3f}, two-sided p = {r['p']:.4f}")
    print(f"95% CI for difference: {r['low'] * 100:+.1f} to {r['high'] * 100:+.1f} points")
    print("Result:", "significant" if r["p"] < ALPHA else "not significant", f"at alpha = {ALPHA}")
    print(f"Approx. visitors per group for 80% power: {r['need']}")
