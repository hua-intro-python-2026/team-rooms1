"""Load and save the team's records in data/records.csv."""
import csv
def load_records(path):
    """Return the records in the CSV file at path; skip rows whose numbers cannot be converted."""
    records = []
    with open(path, encoding= "utf-8", newline= "") as f:
        reader =csv.DictReader(f)
        for row in reader:
            try:
             records.append({
                "room": row["room"],
                "day": row["day"],
                "start": int(row["start"]),
                "end": int(row["end"]),
            })
            except ValueError:
              continue
        return records
                