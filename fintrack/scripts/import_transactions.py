import csv
import requests
import sys

API_URL = "http://localhost:8080/api/transactions"

def import_from_csv(filename):
    success = 0
    failed = 0

    with open(filename, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            transaction = {
                "amount": float(row["amount"]),
                "type": row["type"].upper(),
                "category": row["category"],
                "date": row["date"],
                "note": row.get("note", "")
            }

            response = requests.post(API_URL, json=transaction)

            if response.status_code == 201:
                success += 1
                print(f"Imported: {row['category']} - {row['amount']}")
            else:
                failed += 1
                print(f"Failed: {row} → {response.text}")

    print(f"\nDone. {success} imported, {failed} failed.")

if len(sys.argv) < 2:
    print("Usage: python import_transactions.py <filename.csv>")
    sys.exit(1)

import_from_csv(sys.argv[1])
