# File: budget_classifier.py
def evaluate_budget(income, expenses):
    if income <= 0:
        print('[ERROR] Income must be strictly greater than zero.')
        return None
    if any(e < 0 for e in expenses):
        print('[ERROR] Expenses cannot be negative.')
        return None

    total_exp = sum(expenses)
    savings = income - total_exp
    savings_pct = (savings / income) * 100.0

    status = 'Healthy Financial Plan' if savings_pct >= 30.0 else 'Warning: High Spending'
    print(f'Income: {income} | Expenses: {total_exp} | Savings: {savings_pct:.1f}% ({status})')
    return savings_pct, status


if __name__ == '__main__':
    evaluate_budget(50000.0, [12000.0, 15000.0, 5000.0])
