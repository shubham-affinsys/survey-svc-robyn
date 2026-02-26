import logging
from rest_framework import status
from rest_framework.response import Response
from onboarding.helpers.v1.application_utils import get_latest_version_application
from datetime import datetime

logger = logging.getLogger(__name__)
TENANT = "bbmaster"


def calculate_age(dob_str):
    try:
        try:
            dob = datetime.strptime(dob_str, "%d/%m/%Y")
        except ValueError:
            dob = datetime.fromisoformat(dob_str)

        today = datetime.now(dob.tzinfo) if dob.tzinfo else datetime.now()
        return today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
    except Exception:
        return 40  # default age


def calculate_weighted_score(data_list):
    total_weight = sum(item.get("weight", 0) for item in data_list)
    weighted_sum = sum(item.get("score", 0) * item.get("weight", 0) for item in data_list)
    return round(weighted_sum / total_weight, 2) if total_weight > 0 else 0


def get_risk_rating(score):
    if score >= 80:
        return "Low Risk"
    elif score >= 60:
        return "Medium Risk"
    else:
        return "High Risk"


def assign_score(attribute, value):
    """
    Simple scoring logic (can be extended).
    """
    weight = 5
    score = 50  # default mid value

    if attribute == "Age":
        if value < 25:
            score, weight = 60, 5
        elif 25 <= value <= 45:
            score, weight = 90, 5
        else:
            score, weight = 70, 5

    elif attribute == "Marital Status":
        score, weight = (80, 2) if value == "Married" else (70, 2)

    elif attribute == "Dependents":
        score, weight = (90, 3) if int(value) <= 2 else (70, 3)

    elif attribute == "Employment Type":
        score, weight = (95, 10) if value.lower() in ["salaried", "permanent"] else (75, 10)

    elif attribute == "Years with Employer":
        score, weight = (90, 5) if int(value) >= 2 else (60, 5)

    elif attribute == "Net Monthly Income":
        score, weight = (95, 15) if float(value) >= 50000 else (70, 15)

    elif attribute == "Credit Bureau Score":
        score, weight = (95, 20) if int(value) >= 700 else (65, 20)

    elif attribute == "Past Delinquencies":
        score, weight = (100, 10) if int(value) == 0 else (60, 10)

    elif attribute == "Active Credit Accounts":
        score, weight = (85, 5) if int(value) <= 5 else (70, 5)

    elif attribute == "Utilization Rate":
        score, weight = (90, 5) if float(value) <= 30 else (60, 5)

    elif attribute == "Requested Loan Amount":
        score, weight = (85, 5) if float(value) <= 1000000 else (70, 5)

    elif attribute == "AML/PEP Check":
        score, weight = (95, 2) if value == "Clear" else (50, 2)

    elif attribute == "Fraud Risk Score":
        if value == "Low":
            score, weight = 90, 3
        elif value == "Medium":
            score, weight = 70, 3
        else:
            score, weight = 50, 3

    return score, weight


def callback(request, **kwargs):
    try:
        logger.info(f"Dynamic Risk˚")
        data = request.data
        internal_reference = data.get("internal_reference")

        latest_app = get_latest_version_application(
            internal_reference=internal_reference, tenant=TENANT
        )

        demography = latest_app.get("data", {}).get("personal_information", {})
        dob = demography.get("date_of_birth", {}).get("value", "")
        age = calculate_age(dob)

        family_status = demography.get("family_status", {}).get("value", {}).get("value", "")
        affordability = latest_app.get("data", {}).get("loan_affordability", {})
        dependents = affordability.get("no_of_dependents", {}).get("value", 0)

        income_details = latest_app.get("data", {}).get("income_details", {})
        emp_type = income_details.get("employment_type", {}).get("value", {}).get("value", "")
        years_in_current_employment = int(income_details.get("years_in_current_employment", {}).get("value", 2))
        monthly_net_income = float(income_details.get("monthly_net_income", {}).get("value", 10000))

        credit_history = latest_app.get("data", {}).get("credit_history", {})
        external_credit_bureau_score = int(credit_history.get("external_credit_bureau_score", {}).get("value", 500))
        past_delinquencies = int(credit_history.get("past_delinquencies", {}).get("value", 0))
        number_of_active_credit_accounts = int(credit_history.get("number_of_active_credit_accounts", {}).get("value", 2))
        credit_utilization_rate = float(credit_history.get("credit_utilization_rate", {}).get("value", 10))

        requested_loan_amount = float(affordability.get("requested_loan_amount", {}).get("value", 0))

        raw_data = [
            ("Customer Profile", "Age", age),
            ("Customer Profile", "Marital Status", family_status),
            ("Customer Profile", "Dependents", dependents),
            ("Employment & Income", "Employment Type", emp_type),
            ("Employment & Income", "Years with Employer", years_in_current_employment),
            ("Employment & Income", "Net Monthly Income", monthly_net_income),
            ("Credit History", "Credit Bureau Score", external_credit_bureau_score),
            ("Credit History", "Past Delinquencies", past_delinquencies),
            ("Credit History", "Active Credit Accounts", number_of_active_credit_accounts),
            ("Credit History", "Utilization Rate", credit_utilization_rate),
            ("Product / Loan Request", "Requested Loan Amount", requested_loan_amount),
            ("Risk Indicators", "AML/PEP Check", "Clear"),
            ("Risk Indicators", "Fraud Risk Score", "Medium"),
        ]

        data_list = []
        for category, attribute, value in raw_data:
            score, weight = assign_score(attribute, value)
            data_list.append(
                {"category": category, "attribute": attribute, "value": value, "score": score, "weight": weight}
            )

        risk_score = calculate_weighted_score(data_list)
        risk_rating = get_risk_rating(risk_score)

        response = {
            "data": data_list,
            "risk_score": risk_score,
            "risk_rating": risk_rating,
        }

        logger.debug("Risk calculation completed")
        return Response(response, status=status.HTTP_200_OK)

    except Exception:
        logger.exception("Error in calculating risk")
        return Response(
            {"status": "Failed", "message": "Error in calculating Affordability score"},
            status=status.HTTP_400_BAD_REQUEST,
        )
