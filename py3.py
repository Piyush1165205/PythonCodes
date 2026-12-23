transactions = [
    {"account": 101, "amount": 5000},
    {"account": 102, "amount": 6000},
    {"account": 103, "amount": 7000}
]

summary = {}

for t in transactions:
    account = t["account"]
    amount = t["amount"]

    if amount >= 50000:
        print("Suspicious transactions:", account, amount)

    if account not in summary:
        summary[account] = 0

    summary[account] += amount

print("\nAccount-wise Summary")

for account, total in summary.items():
    if total >= 50000:
        risk = "High"
    else:
        risk = "Low"

    print("Account:", account)
    print("Total Transactions:", total)
    print("Risk:", risk)