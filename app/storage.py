"""Load and save the team's records in data/records.csv."""

import csv


def save_records(records, path):
    """Save records to a CSV file and return the number of records written."""
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["room", "day", "start", "end"])

        writer.writeheader()

        for record in records:
            writer.writerow(record)

    return len(records)



def load_records(path):
    """Return the records in the CSV file at path; skip rows whose numbers cannot be converted."""
    ...
