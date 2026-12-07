import csv
import os
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1]
    with (root / "data_dictionary.csv").open(encoding="utf-8", newline="") as source:
        customer_fields = {
            row["column"]
            for row in csv.DictReader(source)
            if row["table"] == "customers"
        }

    labels = {"annual_income_gbp": "Annual income", "age": "Age"}
    if not labels.keys() <= customer_fields:
        raise ValueError("The dictionary must define annual income and age.")

    with (root / "data" / "customers.csv").open(encoding="utf-8-sig", newline="") as source:
        customers = list(csv.DictReader(source))

    missing_counts = [
        sum(not (row[column] or "").strip() for row in customers)
        for column in labels
    ]

    os.environ.setdefault("MPLCONFIGDIR", str(root / "tmp" / "matplotlib"))
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    output = root / "outputs" / "session_01" / "missing_customer_values.png"
    output.parent.mkdir(parents=True, exist_ok=True)

    figure, axes = plt.subplots(figsize=(7, 3.2), layout="constrained")
    bars = axes.barh(list(labels.values()), missing_counts, color="#245C87", height=0.48)
    axes.invert_yaxis()
    axes.set_title(f"Missing values in {len(customers):,} customer records", loc="left")
    axes.set_xlabel("Customer records with a blank value (count)")
    axes.set_xlim(0, max(missing_counts, default=0) * 1.25 or 1)
    axes.bar_label(
        bars,
        labels=[
            f"{count:,} ({count / len(customers):.1%})" if customers else "0"
            for count in missing_counts
        ],
        padding=5,
    )
    axes.spines[["top", "right"]].set_visible(False)
    figure.savefig(output, dpi=160)
    plt.close(figure)

    print(f"Customer rows checked: {len(customers):,}")
    for label, count in zip(labels.values(), missing_counts, strict=True):
        print(f"{label}: {count:,} blank values")


if __name__ == "__main__":
    main()
