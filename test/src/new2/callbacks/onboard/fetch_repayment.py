import logging
from rest_framework.response import Response
from rest_framework import status
from ...external_api.config.constants import SUCCESS
from interests.utils.emi import generate_amortization_schedule, generate_discrete_amortization_schedule
from metadata.exceptions import StandardException as MetadataStandardException
from dataclasses import asdict
from datetime import datetime
import re

logger = logging.getLogger(__name__)


def callback(request, **kwargs):
    data = request.data
    logger.info(f"Request data: {data}")

    try:
        principal_str = data.get("principal","")
        match = re.search(r"[\d.]+", principal_str)
        if match:
            principal = float(match.group())
        else:
            principal = 0.0
        annual_interest_rate = data.get("annual_interest_rate","")
        annual_interest_rate = float(annual_interest_rate) if annual_interest_rate else 0.0
        raw_value_date = data.get("value_date","")
        value_date = None
        if raw_value_date:
            cleaned = raw_value_date.replace(" ", "")
            value_date = datetime.fromisoformat(cleaned).date()
        tenure_in_months = data.get("maturity_date","")
        tenure_in_months = int(tenure_in_months) if tenure_in_months else 0
        day_count_convention = data.get("day_count_convention","")
        currency_code = data.get("currency_code","")
        rounding_method = data.get("rounding_method","")
        interest_frequency = data.get("interest_frequency","")
        principal_frequency = data.get("principal_frequency", "")
        tenure_in_years = float(tenure_in_months/12)

        if data.get("checkbox"):
            schedule = generate_amortization_schedule(
                principal=principal,
                annual_interest_rate=annual_interest_rate,
                tenure_in_months=tenure_in_months,
                value_date=value_date,
                day_count_convention=day_count_convention,
                currency_code=currency_code,
                rounding_method=rounding_method
            )
            logger.info(f"SCHEDULE -----------> {schedule}")
            parsed_output = {
                'emi': schedule['emi'],
                'breakdown': [asdict(entry) for entry in schedule['breakdown']]
            }
            formatted_breakdown = []
            for entry in parsed_output["breakdown"]:
                installment_date = entry["payment_date"].strftime("%d/%m/%Y")
                principal_amt = entry["principal_payment"]
                interest_amt = entry["interest_payment"]
                total_amt = principal_amt + interest_amt

                formatted_breakdown.append({
                    "total_amount": f"{total_amt:.2f}",
                    "principal_amount": f"{principal_amt:.2f}",
                    "interest_amount": f"{interest_amt:.2f}",
                    "installment_date": installment_date
                })
            parsed_output["breakdown"] = formatted_breakdown

            return Response(
                {
                    "status": SUCCESS,
                    "details": parsed_output
                },
                status=status.HTTP_200_OK
            )

        else:
            schedule = generate_discrete_amortization_schedule(
                principal=principal,
                annual_interest_rate=annual_interest_rate,
                tenure_in_years=tenure_in_years,
                interest_frequency=interest_frequency,
                principal_frequency=principal_frequency,
                value_date=value_date,
                currency_code=currency_code,
                rounding_method=rounding_method
            )
            logger.info(f"SCHEDULE -----------> {schedule}")
            parsed_output = {
                'schedule': [asdict(entry) for entry in schedule['schedule']]
            }
            formatted_schedule = []
            for entry in parsed_output["schedule"]:
                installment_date = entry["payment_date"].strftime("%d/%m/%Y")
                principal_amt = entry["principal_payment"]
                interest_amt = entry["interest_payment"]
                total_amt = principal_amt + interest_amt

                formatted_schedule.append({
                    "total_amount": f"{total_amt:.2f}",
                    "principal_amount": f"{principal_amt:.2f}",
                    "interest_amount": f"{interest_amt:.2f}",
                    "installment_date": installment_date
                })
            parsed_output["breakdown"] = formatted_schedule

            return Response(
                {
                    "status": SUCCESS,
                    "details": parsed_output
                },
                status=status.HTTP_200_OK
            )
    except MetadataStandardException as e:
        raise
    except Exception as e:
        logger.warning(f"{str(e)}")
        raise MetadataStandardException(code="ER-0008", detail="Generate Amortization Schedule Failed!",
                                        status_code=status.HTTP_400_BAD_REQUEST)
