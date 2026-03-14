from logic import add_expense, list_expenses, delete_expense, total_by_category
from export import export_csv

def menu():
    print("\n--- Expense Tracker ---")
    print("1. Pievienot izdevumu")
    print("2. Parādīt izdevumus")
    print("3. Dzēst izdevumu")
    print("4. Kopsavilkums pa kategorijām")
    print("5. Eksportēt CSV")
    print("6. Iziet")

def main():

    while True:
        menu()

        choice = input("Izvēle: ")

        if choice == "1":
            date = input("Datums: ")
            amount = input("Summa: ")
            category = input("Kategorija: ")
            description = input("Apraksts: ")

            add_expense(date, amount, category, description)

        elif choice == "2":
            list_expenses()

        elif choice == "3":
            list_expenses()
            i = int(input("Dzēst kuru numuru: ")) - 1
            delete_expense(i)

        elif choice == "4":
            total_by_category()

        elif choice == "5":
            export_csv()

        elif choice == "6":
            break

        else:
            print("Nepareiza izvēle")

if __name__ == "__main__":
    main()
