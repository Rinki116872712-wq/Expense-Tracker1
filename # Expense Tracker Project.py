# Expense Tracker Project

expenses = []

print("===== EXPENSE TRACKER =====")

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        date = input("Enter Date: ")
        category = input("Enter Category: ")
        description = input("Enter Description: ")

        try:
            amount = float(input("Enter Amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            expenses.append({
                "Date": date,
                "Category": category,
                "Description": description,
                "Amount": amount
            })

            print("Expense Added Successfully!")

        except ValueError:
            print("Please enter a valid amount.")

    elif choice == "2":
        print("\n--- Expense Records ---")

        if not expenses:
            print("No expenses recorded.")

        for expense in expenses:
            print(expense)

    elif choice == "3":
        total = sum(e["Amount"] for e in expenses)
        print("Total Expenses:", len(expenses))
        print("Total Amount Spent: Rs.", total)

    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice. Try again.")