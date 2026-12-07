"""Pool the eight protected-schedule comparisons in the released seasonal tables."""
import csv
from collections import defaultdict
from math import fsum, isclose, isfinite
from pathlib import Path


OUTPUTS = Path(__file__).resolve().parents[1] / "outputs"
METHODS = ("protected_day", "protected_four_weeks", "feasible_oracle", "ceiling")


def read(name):
    with (OUTPUTS / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def summarize(rows, windows):
    releases = {row["release_monday"]: int(row["releases"]) for row in windows
                if row["status"] == "complete"}
    weeks = defaultdict(dict)
    for row in rows:
        day, method = row["release_monday"], row["method"]
        if day not in releases or method in weeks[day]:
            raise ValueError(f"Unexpected or repeated weekly result: {day} {method}")
        if int(row["jobs"]) != releases[day]:
            raise ValueError(f"Allocation count differs from the window record on {day}")
        weeks[day][method] = row
    if set(weeks) != set(releases) or not weeks:
        raise ValueError("Results and completed replay weeks differ")

    baselines = []
    savings = {method: [] for method in METHODS}
    for day, records in sorted(weeks.items()):
        if any(method not in records for method in METHODS):
            raise ValueError(f"Missing a comparison on {day}")
        baseline = float(records["protected_day"]["all_baseline_kg"])
        if not isfinite(baseline) or baseline <= 0:
            raise ValueError(f"Invalid all-job baseline on {day}")
        baselines.append(baseline)
        for method in METHODS:
            row = records[method]
            value = float(row["saved_all_kg"])
            if not isfinite(value) or not isclose(float(row["all_baseline_kg"]), baseline, rel_tol=1e-12):
                raise ValueError(f"Invalid saving or unmatched baseline on {day}: {method}")
            savings[method].append(value)
    # Weeks have different job volumes. Pool kilograms before calculating the percentage.
    return sum(releases.values()), fsum(baselines), {k: fsum(v) for k,v in savings.items()}


if __name__ == "__main__":
    jobs, baseline, amounts = summarize(read("seasonal.csv"), read("seasonal_windows.csv"))
    print(f"{jobs:,} allocations, all-job baseline {baseline:,.2f} kg CO2")
    for name, kg in amounts.items():
        print(f"{name:22} {kg:9,.2f} kg   {100 * kg / baseline:.4f}%")
