"""Investment Calculator logic (no user interface)"""

from decimal import Decimal, ROUND_HALF_UP
CENTS = Decimal('0.01')

def round_money(value):
    """Round a value to cents, rounding halves up (like banks do)."""
    return value.quantize(CENTS, rounding=ROUND_HALF_UP)

def calculate_interest(balance, rate_percent):
    """Return one year of interest on the balance, rounded to cents."""
    interest = balance * rate_percent / 100
    return round_money(interest)

def build_schedule(initial_amount, rate_percent, years):
    """Return a list with one row (a dictionary) for each year."""
    schedule = []
    balance = round_money(initial_amount)

    for year in range(1, years + 1):
        interest = calculate_interest(balance, rate_percent)
        end_balance = balance + interest
        schedule.append({
            "year": year,
            "start_balance": balance,
            "interest": interest,
            "end_balance": end_balance
        })
        balance = end_balance

    return schedule