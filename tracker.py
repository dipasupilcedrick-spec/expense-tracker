
# Expense Tracker - Installment 7: Remembers and Never Crashes
# Author: John Cedrick D. Dipasupil
# Saves expenses to a file and validates user input.

def print_banner():
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)


def print_menu():
    print("\nMAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


def print_footer(name):
    print("-" * 40)
    print(f"Made by: {name}  |  Installment 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    tax = subtotal * (tax_percent / 100)
    return tax


def size_message(amount):
    if amount > 200:
        return "  Huge expense - are you sure?"
    elif amount > 100:
        return "  Big expense."
    elif amount > 50:
        return "  Moderate expense."
    else:
        return "  Small expense."


def ask_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("Please enter a number, e.g. 4.50")


def load_expenses():
    expenses = []

    try:
        file = open("expenses.csv", "r")

        for line in file:
            line = line.strip()

            if line == "":
                continue

            parts = line.split(",")

            item = parts[0]
            amount = float(parts[1])
            category = parts[2]

            expense = {
                "item": item,
                "amount": amount,
                "category": category
            }

            expenses.append(expense)

        file.close()
        print(f"Loaded {len(expenses)} saved expenses.")

    except FileNotFoundError:
        print("No saved expenses yet.")

    return expenses


def save_expenses(expenses):
    file = open("expenses.csv", "w")

    for expense in expenses:
        file.write(
            f"{expense['item']},{expense['amount']},{expense['category']}\n"
        )

    file.close()


def add_expense(expenses):
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    print(size_message(amount))

    save_expenses(expenses)


def show_expenses(expenses):
    print("\nALL EXPENSES")

    if len(expenses) == 0:
        print("No expenses recorded yet.")
    else:
        for number, expense in enumerate(expenses, start=1):
            print(
                f"{number}. {expense['item']} "
                f"({expense['category']}): ${expense['amount']:.2f}"
            )


def show_total(expenses, tax_percent, budget):
    subtotal = 0
    count = len(expenses)

    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = total > budget
    left = budget - total

    print(f"\nExpenses:\t{count}")
    print(f"Subtotal:\t${subtotal:.2f}")
    print(f"Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"Grand total:\t${total:.2f}")

    if over_budget:
        print(f"Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.90:
        print(f"Careful: only ${left:.2f} left.")
    else:
        print(f"Within budget. ${left:.2f} left.")


def main():
    expenses = load_expenses()

    print_banner()

    print("\nWelcome! This is your personal expense tracker.\n")

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")

    print(f"Welcome, {name}!")

    while True:
        print_menu()

        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            print(f"Goodbye, {name}!")
            print_footer(name)
            break

        else:
            print("Please choose 1, 2, 3 or 4.")


main()
