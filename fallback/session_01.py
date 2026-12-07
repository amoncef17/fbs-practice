"""Session 1 fallback: a data-quality report and one chart.

Use this only when the facilitator says so. Run it from the lab folder:
    python fallback/session_01.py
It reads data/customers.csv and data/savings_accounts.csv, changes nothing in data/,
and writes its results to outputs/fallback_session_01/.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")                      # save charts to files without opening a window
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs" / "fallback_session_01"
OUT.mkdir(parents=True, exist_ok=True)

customers = pd.read_csv(ROOT / "data" / "customers.csv")
savings = pd.read_csv(ROOT / "data" / "savings_accounts.csv")

# One row should be one customer (customers.csv) and one account (savings_accounts.csv).
# An age above 120 is impossible. A rate below 0.1 is probably a decimal (0.035) stored instead of a percentage (3.5).
checks = [
    ("customers", "rows", len(customers)),
    ("customers", "distinct customer IDs", customers["customer_id"].nunique()),
    ("customers", "age missing", customers["age"].isna().sum()),
    ("customers", "age above 120", (customers["age"] > 120).sum()),
    ("customers", "income missing", customers["annual_income_gbp"].isna().sum()),
    ("savings", "rows", len(savings)),
    ("savings", "distinct account IDs", savings["account_id"].nunique()),
    ("savings", "exact duplicate rows", savings.duplicated().sum()),
    ("savings", "open_date missing", savings["open_date"].isna().sum()),
    ("savings", "negative balance at 31 Dec 2024", (savings["balance_2024_12_31_gbp"] < 0).sum()),
    ("savings", "interest rate below 0.1", (savings["interest_rate_pct"] < 0.1).sum()),
    ("savings", "customer_id not in customers", (~savings["customer_id"].isin(customers["customer_id"])).sum()),
]
report = pd.DataFrame(checks, columns=["table", "check", "count"])
report["count"] = report["count"].astype(int)
report.to_csv(OUT / "data_quality_report.csv", index=False)
print(report.to_string(index=False))

# One chart: the age distribution, with impossible ages left out and counted in the title.
ages = customers["age"].where(customers["age"] <= 120)
fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(ages.dropna(), bins=40, color="#4C72B0")
ax.set_title(f"Customer age (missing: {customers['age'].isna().sum()}; above 120 left out: {(customers['age'] > 120).sum()})")
ax.set_xlabel("Age at 31 Dec 2024 (years)")
ax.set_ylabel("Customers")
fig.tight_layout()
fig.savefig(OUT / "age_distribution.png", dpi=120, metadata={"Software": None})

key = {f"{t}: {c}": int(n) for t, c, n in checks}      # same names as the answer key
(OUT / "key_numbers.json").write_text(json.dumps(key, indent=2, sort_keys=True) + "\n")
print(f"Saved to {OUT.relative_to(ROOT)}")
