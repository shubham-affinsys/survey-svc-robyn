import logging
from rest_framework import status
from rest_framework.response import Response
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

logger = logging.getLogger(__name__)
tenant = "bbmaster"

def callback(request, **kwargs):
    logger.debug(f"Request data: {request.data}")
    logger.debug(f"KWARGS: {kwargs}")

    data = request.data
    try:
        principal = serialize_float(data['total_loan_amount'])
        annual_interest_rate = serialize_perc(data['annual_interest_rate'])
        tenure_months = serialize_int(data['loan_term'])
        collateral_value = serialize_int(data.get("collateral_value"))
        monthly_interest_rate = annual_interest_rate / (12 * 100)
        emi_numerator = principal * monthly_interest_rate * ((1 + monthly_interest_rate) ** tenure_months)
        emi_denominator = ((1 + monthly_interest_rate) ** tenure_months) - 1
        emi = emi_numerator / emi_denominator

        ltv_ratio = (principal / collateral_value) * 100 if collateral_value else None

        # Calculate total amount payable
        total_amount_payable = emi * tenure_months

        # Calculate total interest payable
        total_interest_payable = total_amount_payable - principal
        res = {
            "status": "Success",
            "monthly_credit_life_premium": math.ceil(emi),
            "total_interest": math.ceil(total_interest_payable),
            "ltv_ratio": round(ltv_ratio, 2) if ltv_ratio is not None else None,
            "total_amount_payable": math.ceil(total_amount_payable)
        }
        return Response(res)
    except Exception as e:
        logger.error("Error in calculating EMI")
        return Response({"status": "Failed", "message": "Error in calculating EMI"}, status=status.HTTP_400_BAD_REQUEST)