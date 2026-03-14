import csv
from storage import load_data

def export_csv():
    expenses = load_data()

    with open("expenses.csv", "w", newline="") as f:
        writer = csv.writer(f)

        writer.writerow(["date", "amount", "category", "description"])

        for e in expenses:
            writer.writerow([
                e["date"],
                e["amount"],
                e["category"],
                e["description"]
            ])

    print("Eksportēts uz expenses.csv")
