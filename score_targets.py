#!/usr/bin/env python3
"""Rebuild the M&A target ranking from public-data inputs.

No external packages required.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "target_universe.csv"
OUTPUT = ROOT / "data" / "scored_targets.csv"

WEIGHTS = {
    "ai": 0.25,
    "adjacency": 0.20,
    "geography": 0.15,
    "scale": 0.15,
    "growth": 0.075,
    "profit": 0.075,
    "availability": 0.10,
}

def scale_score(emp):
    emp = int(float(emp))
    if 800 <= emp <= 5000: return 5
    if 5000 < emp <= 8000: return 4
    if 8000 < emp <= 12000: return 3
    if 12000 < emp <= 18000: return 2
    return 1

def growth_score(g):
    g = float(g)
    if g >= 0.10: return 5
    if g >= 0.05: return 4
    if g >= 0: return 3
    if g > -0.05: return 2
    return 1

def profit_score(m):
    m = float(m)
    if m >= 0.15: return 5
    if m >= 0.10: return 4
    if m >= 0.07: return 3
    if m >= 0.04: return 2
    return 1

def score(row):
    ss = scale_score(row["employees"])
    gs = growth_score(row["growth"])
    ps = profit_score(row["profit_margin"])
    value = 20 * (
        float(row["ai_score"]) * WEIGHTS["ai"]
        + float(row["adjacency"]) * WEIGHTS["adjacency"]
        + float(row["geo_score"]) * WEIGHTS["geography"]
        + ss * WEIGHTS["scale"]
        + gs * WEIGHTS["growth"]
        + ps * WEIGHTS["profit"]
        + float(row["availability"]) * WEIGHTS["availability"]
    )
    return ss, gs, ps, round(value, 1)

with INPUT.open(encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

for row in rows:
    ss, gs, ps, composite = score(row)
    row["scale_score"] = ss
    row["growth_quality_score"] = gs
    row["profit_quality_score"] = ps
    row["composite_score"] = composite
    row["decision"] = "SHORTLIST" if composite >= 85 and float(row["availability"]) >= 3 else "WATCH / EXCLUDE"

rows.sort(key=lambda r: (-float(r["composite_score"]), r["company"]))
for idx, row in enumerate(rows, 1):
    row["rank"] = idx

fields = [
    "rank","company","hq","employees","growth","profit_metric","profit_margin",
    "ai_score","adjacency","geo_score","scale_score","growth_quality_score",
    "profit_quality_score","availability","composite_score","decision","status","risk_note"
]

with OUTPUT.open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    for row in rows:
        writer.writerow({k: row.get(k, "") for k in fields})

print(f"Wrote {OUTPUT}")
for row in rows:
    print(f"{row['rank']:>2}. {row['company']:<28} {float(row['composite_score']):>5.1f}  {row['decision']}")
