from storage import load_data, save_data

def add_expense(date, amount, category, description):
    expenses = load_data()

    expense = {
        "date": date,
        "amount": float(amount),
        "category": category,
        "description": description
    }

    expenses.append(expense)
    save_data(expenses)

def list_expenses():
    expenses = load_data()

    if not expenses:
        print("Nav izdevumu")
        return

    for i, e in enumerate(expenses, start=1):
        print(f"{i}. {e['date']} | {e['category']} | {e['amount']} EUR | {e['description']}")

def delete_expense(index):
    expenses = load_data()

    if 0 <= index < len(expenses):
        expenses.pop(index)
        save_data(expenses)
        print("Izdevums dzēsts")
    else:
        print("Nepareizs numurs")

def total_by_category():
    expenses = load_data()

    totals = {}

    for e in expenses:
        cat = e["category"]
        totals[cat] = totals.get(cat, 0) + e["amount"]

    print("\nKopsavilkums:")
    for cat, amount in totals.items():
        print(f"{cat}: {amount:.2f} EUR")
