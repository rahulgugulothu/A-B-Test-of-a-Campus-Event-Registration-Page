"""Creates the synthetic experiment.csv. Completion counts are chosen by hand."""
import csv, random

random.seed(4)
rows = []
for group, n, done in (("A", 200, 60), ("B", 200, 78)):
    flags = [1] * done + [0] * (n - done)
    random.shuffle(flags)
    rows += [(f"{group}{i:03d}", group, f) for i, f in enumerate(flags, 1)]

with open("experiment.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["visitor_id", "group", "completed"])
    w.writerows(rows)
