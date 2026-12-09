"""Every shipment needs a unique tracking number, a sane weight, and a known carrier and service."""
import csv
import sys

CARRIERS = ("NLX", "PDQ", "TRK")
SERVICES = ("standard", "express", "freight")


def main():
    with open("data/shipments.csv", newline="") as handle:
        rows = list(csv.DictReader(handle))
    failures = []
    seen = set()
    for number, row in enumerate(rows, start=2):
        tracking = row["tracking"]
        if tracking in seen:
            failures.append(f"line {number}: tracking {tracking} is already used")
        seen.add(tracking)
        weight = float(row["weight_kg"])
        if not 0.1 <= weight <= 70:
            failures.append(f"line {number}: tracking {tracking} weighs {weight} kg, allowed 0.1 to 70")
        if row["carrier"] not in CARRIERS:
            failures.append(f"line {number}: tracking {tracking} has unknown carrier {row['carrier']}")
        if row["service"] not in SERVICES:
            failures.append(f"line {number}: tracking {tracking} has unknown service {row['service']}")

    if failures:
        print("Shipment failures:")
        for failure in failures:
            print(f"- {failure}")
        sys.exit(1)
    print(f"All {len(rows)} shipments pass the data checks")


if __name__ == "__main__":
    main()
