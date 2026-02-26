import math
def serialize_int(data):
    try:
        i = int(data)
        return i
    except ValueError as verr:
        return None  # do job to handle: s does not contain anything convertible to int
    except Exception as ex:
        return None


def serialize_float(data):
    try:
        i = float(data)
        return i
    except ValueError as verr:
        return None  # do job to handle: s does not contain anything convertible to int
    except Exception as ex:
        return None


def serialize_perc(data):
    try:
        i = float(data)
        return i
    except ValueError as verr:
        return None  # do job to handle: s does not contain anything convertible to int
    except Exception as ex:
        return None


def calculate_loan_details(data):
    principal = serialize_float(data['total_loan_amount'])
    annual_interest_rate = serialize_perc(data['annual_interest_rate'])
    tenure_months = serialize_int(data['loan_term'])
    # Convert annual interest rate to monthly interest rate
    monthly_interest_rate = annual_interest_rate / (12 * 100)

    # Calculate EMI
    emi_numerator = principal * monthly_interest_rate * ((1 + monthly_interest_rate) ** tenure_months)
    emi_denominator = ((1 + monthly_interest_rate) ** tenure_months) - 1
    emi = emi_numerator / emi_denominator

    # Calculate total amount payable
    total_amount_payable = emi * tenure_months

    # Calculate total interest payable
    total_interest_payable = total_amount_payable - principal
    res = {
        "monthly_credit_life_premium": math.ceil(emi),
        "total_interest": math.ceil(total_interest_payable),
        "total_amount_payable": math.ceil(total_amount_payable)
    }
    return res


def evaluate_risk(data: dict, pk: str, identity: dict):
    return calculate_loan_details(data)
