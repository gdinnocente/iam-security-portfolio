"""Demonstrate CSV file operations with a fictional license inventory."""

import csv
from pathlib import Path
from tempfile import TemporaryDirectory

FIELDS = ("product", "purchased", "assigned")


def write_records(path: Path, records: list[dict], append: bool = False) -> None:
    with path.open("a" if append else "w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        if not append:
            writer.writeheader()
        writer.writerows(records)


def available(purchased: int, assigned: int) -> int:
    if purchased < 0 or assigned < 0 or assigned > purchased:
        raise ValueError("Invalid license counts")
    return purchased - assigned


def main() -> None:
    with TemporaryDirectory() as folder:
        path = Path(folder) / "demo-licenses.csv"
        write_records(path, [
            {"product": "Email", "purchased": 25, "assigned": 19},
            {"product": "Office", "purchased": 20, "assigned": 18},
        ])
        write_records(path, [
            {"product": "Reporting", "purchased": 10, "assigned": 4},
        ], append=True)

        with path.open(encoding="utf-8", newline="") as handle:
            records = list(csv.DictReader(handle))

        print(f"{'Product':<15} {'Assigned':<10} {'Purchased':<11} {'Available'}")
        for row in records:
            purchased = int(row["purchased"])
            assigned = int(row["assigned"])
            print(f"{row['product']:<15} {assigned:<10} {purchased:<11} {available(purchased, assigned)}")
        print(f"Records processed: {len(records)}")


if __name__ == "__main__":
    main()
