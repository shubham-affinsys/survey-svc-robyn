import logging
from rest_framework import status
from rest_framework.response import Response
import math

def serialize_int(data):
    try:
        return int(data)
    except (ValueError, TypeError):
        return None

def serialize_float(data):
    try:
        return float(data)
    except (ValueError, TypeError):
        return None

def serialize_perc(data):
    try:
        return float(data)
    except (ValueError, TypeError):
        return None

logger = logging.getLogger(__name__)

def callback(request, **kwargs):
    data = request.data
    principal = serialize_float(data['total_loan_amount'])
    annual_interest_rate = serialize_perc(data['annual_interest_rate'])
    tenure_months = serialize_int(data['loan_term'])
    collateral_value = serialize_int(data.get("collateral_value", 0))
    months_array = data.get('months', [])
    amounts_array = data.get('amounts', [])

    ltv_ratio = (principal / collateral_value) * 100 if collateral_value else None

    if not all([principal, annual_interest_rate, tenure_months]):
        return Response({"status": "Failed", "message": "Invalid input data"}, status=status.HTTP_400_BAD_REQUEST)

    # Build tranches
    tranches = []
    for i in range(min(len(months_array), len(amounts_array))):
        month = serialize_int(months_array[i])
        amount_percent = serialize_float(amounts_array[i])
        if month and amount_percent and 0 < month <= tenure_months:
            tranches.append({"month": month, "amount": principal * (amount_percent / 100)})

    monthly_interest_rate = annual_interest_rate / (12 * 100)
    
    # Disbursement schedule
    disbursement_schedule = [0] * (tenure_months + 1)
    for tranche in tranches:
        disbursement_schedule[tranche["month"]] += tranche["amount"]

    # Amortization schedule
    amortization_schedule = []
    balance = 0
    total_disbursed = 0
    
    for month in range(1, tenure_months + 1):
        # Add disbursement
        current_disbursement = disbursement_schedule[month]
        total_disbursed += current_disbursement
        balance += current_disbursement
        
        # Calculate EMI only if there's a balance
        if balance > 0:
            # Standard EMI formula applied to current balance over remaining months
            remaining_months = tenure_months - month + 1
            emi_numerator = balance * monthly_interest_rate * (1 + monthly_interest_rate) ** remaining_months
            emi_denominator = ((1 + monthly_interest_rate) ** remaining_months) - 1
            current_emi = emi_numerator / emi_denominator if emi_denominator != 0 else balance / remaining_months
            
            interest_payment = balance * monthly_interest_rate
            principal_payment = min(current_emi - interest_payment, balance)  # Ensure we don't overpay
            balance -= principal_payment
        else:
            current_emi = 0
            interest_payment = 0
            principal_payment = 0

        amortization_schedule.append({
            "month": month,
            "emi": math.ceil(current_emi),
            "principal_payment": math.ceil(principal_payment),
            "interest_payment": math.ceil(interest_payment),
            "remaining_balance": math.floor(balance),
            "disbursed_this_month": math.ceil(current_disbursement),
            "total_disbursed": math.ceil(total_disbursed)
        })

    # Calculate totals
    total_interest = sum(entry["interest_payment"] for entry in amortization_schedule)
    total_amount_payable = total_interest + principal

    # Format tranches
    formatted_tranches = [{"tranche": math.ceil(t["amount"]), "month": t["month"], 
                          "percentage": math.ceil((t["amount"] / principal) * 100)} for t in tranches]

    return Response({
        "status": "Success",
        "monthly_credit_life_premium": math.ceil(amortization_schedule[-1]["emi"]),
        "total_interest": math.ceil(total_interest),
        "ltv_ratio": round(ltv_ratio, 2) if ltv_ratio is not None else None,
        "total_amount_payable": math.ceil(total_amount_payable),
        "tranches": formatted_tranches,
        "amortization_schedule": amortization_schedule
    })