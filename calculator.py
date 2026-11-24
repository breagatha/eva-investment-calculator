"""Investment Calculator logic (no user interface)"""

from decimal import Decimal, ROUND_HALF_UP, getcontext
getcontext().prec = 50

CENTS = Decimal('0.01')
MAX_AMOUNT = Decimal("1000000000")  # 1 billion
MAX_RATE = Decimal("100")  # 100 percent
MAX_YEARS = 100  # 100 years

def round_money(value):
    """Round a value to cents, rounding halves up (like banks do)."""
    return value.quantize(CENTS, rounding=ROUND_HALF_UP)

def calculate_interest(balance, rate_percent):
    """Return one year of interest on the balance, rounded to cents."""
    interest = balance * rate_percent / 100
    return round_money(interest)

def validate_inputs(initial_amount, rate_percent, years):
    """Raise ValueError if any of the inputs are invalid."""
    if initial_amount <= 0 or initial_amount > MAX_AMOUNT:
        raise ValueError("Initial amount must be greater than 0 and at most $1,000,000,000.")
    if rate_percent <= 0 or rate_percent > MAX_RATE:
        raise ValueError("Interest rate must be greater than 0% and at most 100%.")
    if not isinstance(years, int) or years < 1 or years > MAX_YEARS:
        raise ValueError("Years must be a whole number from 1 to 100.")

def build_schedule(initial_amount, rate_percent, years):
    """Return a list with one row (a dictionary) for each year."""
    validate_inputs(initial_amount, rate_percent, years)
    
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