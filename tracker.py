
# Expense Tracker - Installment 6: Every Job a Function
# Author: John Cedrick D. Dipasupil
# Organizes the expense tracker using functions.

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
    print(f"Made by: {name}  |  Installment 6")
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


def add_expense(expenses):
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    print(size_message(amount))


def show_expenses(expenses):
    print("\nALL EXPENSES")

    if len(expenses) == 0:
        print("No expenses recorded yet.")
    else:
        for number, expense in enumerate(expenses, start=1):
            print(
                f"{number}. {expense['item']} "
                f"({expense['category']}): ${expense['amount']}"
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
    print(f"Subtotal:\t${subtotal}")
    print(f"Tax ({tax_percent}%):\t${tax}")
    print(f"Grand total:\t${total}")

    if over_budget:
        print(f"Over budget by ${total - budget}!")
    elif total > budget * 0.90:
        print(f"Careful: only ${left} left.")
    else:
        print(f"Within budget. ${left} left.")


def main():
    expenses = []

    print_banner()

    print("\nWelcome! This is your personal expense tracker.\n")

    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))

    print(f"Welcome, {name}!")

    while True:
        print_menu()

        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            print(f"Goodbye, {name}!")
            print_footer("John Cedrick D. Dipasupil")
            break

        else:
            print("Please choose 1, 2, 3 or 4.")


main()
