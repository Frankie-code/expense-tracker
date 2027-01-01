from datetime import date

def add_expense(expenses, amount, category):
    expense = {
        "date": date.today().isoformat(),
        "amount": amount,
        "category": category,
    }
    expenses.append(expense)

def list_expenses(expenses):
    for expense in expenses:
        print(expense["date"], expense["category"], f"${expense['amount']:.2f}")

expenses = [
    {"date": "2026-12-30", "amount": 4.50, "category": "food"},
    {"date": "2026-12-30", "amount": 12.00, "category": "transport"},
    {"date": "2026-12-31", "amount": 8.20, "category": "food"},
]

add_expense(expenses, 6.80, "coffee")

list_expenses(expenses)





