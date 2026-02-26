from risk_engine.models import RiskParameters
# from retail_onboarding.models import SingleCIFRT
from .db_utils import extract_additional_data_new
import logging
import json
from .serializer import RiskParametersSerializer
from rest_framework.exceptions import ValidationError

logger = logging.getLogger(__name__)


def map_pep(pep: bool) -> str:
    if pep:
        return "PEP_1"
    else:
        return "PEP_2"


def map_adverse_media(adverse_media: bool) -> str:
    if adverse_media:
        return "AM_1"
    else:
        return "AM_2"


def map_screening_status(screening_status: bool) -> str:
    if screening_status:
        return "SS_1"
    else:
        return "SS_2"


def calculate_customer_acquisition_risk(RISK_RATING: float) -> str:
    if RISK_RATING <= 10:
        result = "Low Risk"
    elif RISK_RATING <= 15:
        result = "Medium Risk"
    elif RISK_RATING <= 40:
        result = "High Risk"
    elif RISK_RATING > 200:
        result = "Extreme Risk"
    else:
        result = ""
    return result


def calculate_purpose_of_account_opening_risk(RISK_RATING: float) -> str:
    if RISK_RATING <= 10:
        result = "Low Risk"
    elif RISK_RATING <= 15:
        result = "Medium Risk"
    elif RISK_RATING <= 40:
        result = "High Risk"
    elif RISK_RATING < 410:
        result = "Extreme Risk"
    else:
        result = ""
    return result


def calculate_country_risk_one(RISK_RATING: float) -> str:
    if RISK_RATING <= 10:
        result = "Low Risk"
    elif RISK_RATING <= 15:
        result = "Medium Risk"
    elif RISK_RATING <= 40:
        result = "High Risk"
    elif RISK_RATING < 200:
        result = "Extreme Risk"
    else:
        result = ""
    return result


def calculate_country_risk_two(RISK_RATING: float) -> str:
    if RISK_RATING <= 10:
        result = "Low Risk"
    elif RISK_RATING <= 15:
        result = "Medium Risk"
    elif RISK_RATING <= 40:
        result = "High Risk"
    elif RISK_RATING < 410:
        result = "Extreme Risk"
    else:
        result = ""
    return result


def calculate_residential_status_risk(RISK_RATING: float) -> str:
    if RISK_RATING <= 10:
        result = "Low Risk"
    elif RISK_RATING <= 15:
        result = "Medium Risk"
    elif RISK_RATING <= 40:
        result = "High Risk"
    elif RISK_RATING < 200:
        result = "Extreme Risk"
    else:
        result = ""
    return result


def calculate_nature_of_business_risk(RISK_RATING: float) -> str:
    if RISK_RATING <= 10:
        result = "Low Risk"
    elif RISK_RATING <= 15:
        result = "Medium Risk"
    elif RISK_RATING <= 40:
        result = "High Risk"
    elif RISK_RATING < 410:
        result = "Extreme Risk"
    else:
        result = ""
    return result


def calculate_preferred_transaction_mode_risk(RISK_RATING: float) -> str:
    if RISK_RATING <= 10:
        result = "Low Risk"
    elif RISK_RATING <= 15:
        result = "Medium Risk"
    elif RISK_RATING <= 40:
        result = "High Risk"
    elif RISK_RATING < 200:
        result = "Extreme Risk"
    else:
        result = ""
    return result


def calculate_monthly_average_turnover_risk(RISK_RATING: float) -> str:
    if RISK_RATING <= 10:
        result = "Low Risk"
    elif RISK_RATING <= 15:
        result = "Medium Risk"
    elif RISK_RATING <= 40:
        result = "High Risk"
    elif RISK_RATING < 200:
        result = "Extreme Risk"
    else:
        result = ""
    return result


def calculate_pep_risk(RISK_RATING: float) -> str:
    if RISK_RATING <= 10:
        result = "Low Risk"
    elif RISK_RATING <= 15:
        result = "Medium Risk"
    elif RISK_RATING <= 40:
        result = "High Risk"
    elif RISK_RATING < 200:
        result = "Extreme Risk"
    else:
        result = ""
    return result


def calculate_adverse_media_risk(RISK_RATING: float) -> str:
    if RISK_RATING <= 10:
        result = "Low Risk"
    elif RISK_RATING <= 15:
        result = "Medium Risk"
    elif RISK_RATING <= 40:
        result = "High Risk"
    elif RISK_RATING < 200:
        result = "Extreme Risk"
    else:
        result = ""
    return result


def calculate_screening_status_risk_one(RISK_RATING: float) -> str:
    if RISK_RATING <= 10:
        result = "Low Risk"
    elif RISK_RATING <= 15:
        result = "Medium Risk"
    elif RISK_RATING <= 40:
        result = "High Risk"
    elif RISK_RATING < 410:
        result = "Extreme Risk"
    else:
        result = ""
    return result


def calculate_screening_status_risk_two(RISK_RATING: float) -> str:
    if RISK_RATING <= 10:
        result = "Low Risk"
    elif RISK_RATING <= 15:
        result = "Medium Risk"
    elif RISK_RATING <= 40:
        result = "High Risk"
    elif RISK_RATING < 200:
        result = "Extreme Risk"
    else:
        result = ""
    return result


def calculate_share_holding_risk(RISK_RATING: float) -> str:
    if RISK_RATING <= 10:
        result = "Low Risk"
    elif RISK_RATING <= 15:
        result = "Medium Risk"
    elif RISK_RATING <= 40:
        result = "High Risk"
    elif RISK_RATING < 200:
        result = "Extreme Risk"
    else:
        result = ""
    return result


def calculate_total_risk_score_rating(RISK_RATING: float) -> str:
    if RISK_RATING > 350:
        risk_category = "Extreme Risk"
    elif RISK_RATING > 130:
        risk_category = "High Risk"
    elif RISK_RATING > 89:
        risk_category = "Medium Risk"
    elif RISK_RATING < 10:
        risk_category = "Not Scored"
    else:
        risk_category = "Low Risk"

    return risk_category


def calculate_risk_control_requirement(risk_rating: str) -> str:
    if risk_rating == "Extreme Risk":
        action = "DERISK OR PROHIBITED"
    elif risk_rating == "High Risk":
        action = "EDD"
    elif risk_rating == "Medium Risk":
        action = "MDD"
    elif risk_rating == "Low Risk":
        action = "SDD"
    else:
        action = "Not DEFINED"
    return action


def evaluate_risk(data: dict, pk: str, identity: dict):
    try:
        serializer = RiskParametersSerializer(data=data)

        if serializer.is_valid(raise_exception=True):
            corrected_data = serializer.validated_data

            logger.info(f"identity : {identity}")
            tenant = identity['tenant']

            customer_acquisition_parameter_identity = corrected_data['method_of_customer_acquisition']
            purpose_of_account_opening_parameter_identity = corrected_data['purpose_of_account_opening']
            country_risk_parameter_identity = corrected_data['country_risk']
            residential_status_parameter_identity = corrected_data['residential_status']
            nature_of_business_api_value = corrected_data['nature_of_business']
            preferred_transaction_mode_parameter_identity = corrected_data['preferred_transaction_mode']
            monthly_average_turnover_parameter_identity = corrected_data['monthly_average_turnover']

            if RiskParameters.objects.filter(tenant=tenant,
                                             parameter_identity=customer_acquisition_parameter_identity).values():
                customer_acquisition_risk = RiskParameters.objects.filter(tenant=tenant,
                                                                          parameter_identity=customer_acquisition_parameter_identity).values().first()[
                    'risk_score']
                customer_acquisition_risk_rating = calculate_customer_acquisition_risk(customer_acquisition_risk)
            else:
                raise ValidationError("Method of Customer Acquisition parameter not found")

            if RiskParameters.objects.filter(tenant=tenant,
                                             parameter_identity=purpose_of_account_opening_parameter_identity).values():

                purpose_of_account_opening_risk = RiskParameters.objects.filter(tenant=tenant,
                                                                                parameter_identity=purpose_of_account_opening_parameter_identity).values().first()[
                    'risk_score']
                purpose_of_account_opening_risk_rating = calculate_purpose_of_account_opening_risk(
                    purpose_of_account_opening_risk)
            else:
                raise ValidationError("Purpose of Account Opening parameter not found")

            if RiskParameters.objects.filter(tenant=tenant,
                                             parameter_identity=country_risk_parameter_identity).values():

                country_risk = RiskParameters.objects.filter(tenant=tenant,
                                                             parameter_identity=country_risk_parameter_identity).values().first()[
                    'risk_score']

                if country_risk_parameter_identity in ["MM", "CU", "IR", "IQ", "KP", "LY", "NK", "SD", "SY"]:
                    country_risk_rating = calculate_country_risk_two(country_risk)
                else:
                    country_risk_rating = calculate_country_risk_one(country_risk)
            else:
                raise ValidationError("Country Risk parameter not found")

            if RiskParameters.objects.filter(tenant=tenant,
                                             parameter_identity=residential_status_parameter_identity).values():

                residential_status_risk = RiskParameters.objects.filter(tenant=tenant,
                                                                        parameter_identity=residential_status_parameter_identity).values().first()[
                    'risk_score']
                residential_status_risk_rating = calculate_residential_status_risk(residential_status_risk)
            else:
                raise ValidationError("Residential Status parameter not found")

            if RiskParameters.objects.filter(tenant=tenant, category="PROFESSION_RISK",
                                             api_value=nature_of_business_api_value).values():

                nature_of_business_risk = RiskParameters.objects.filter(tenant=tenant, category="PROFESSION_RISK",
                                                                        api_value=nature_of_business_api_value).values().first()[
                    'risk_score']
                nature_of_business_risk_rating = calculate_nature_of_business_risk(nature_of_business_risk)
            else:
                raise ValidationError("Nature of Business parameter not found")

            if RiskParameters.objects.filter(tenant=tenant,
                                             parameter_identity=preferred_transaction_mode_parameter_identity).values():

                preferred_transaction_mode_risk = RiskParameters.objects.filter(tenant=tenant,
                                                                                parameter_identity=preferred_transaction_mode_parameter_identity).values().first()[
                    'risk_score']
                preferred_transaction_mode_risk_rating = calculate_preferred_transaction_mode_risk(
                    preferred_transaction_mode_risk)
            else:
                raise ValidationError("Preferred Transaction Mode parameter not found")

            if RiskParameters.objects.filter(tenant=tenant,
                                             parameter_identity=monthly_average_turnover_parameter_identity).values():

                monthly_average_turnover_risk = RiskParameters.objects.filter(tenant=tenant,
                                                                              parameter_identity=monthly_average_turnover_parameter_identity).values().first()[
                    'risk_score']
                monthly_average_turnover_risk_rating = calculate_monthly_average_turnover_risk(
                    monthly_average_turnover_risk)
            else:
                raise ValidationError("Monthly Average Turnover parameter not found")

            # obj=SingleCIFRT.objects.get(internal_reference=data["internal_reference"], tenant=tenant)
            # additional_data = json.loads(obj.additional_data)
            complete_data = extract_additional_data_new(tenant, data["internal_reference"])
            logger.info(f"new data is ---{complete_data}")
            # complete_data = extract_additional_data(tenant, data['internal_reference'])
            # additional_data = json.loads(complete_data[0]['additional_data'])
            additional_data = complete_data[0]['additional_data']
            logger.info(f"Additional Data : {additional_data}")
            clarify_check_result = additional_data['clarify_check_result']
            logger.info(f"Clarify Check Result : {clarify_check_result}")
            # data=extract_additional_data(tenant,)

            pep_parameter_identity = map_pep(clarify_check_result["pep"])
            # pep_parameter_identity=corrected_data['pep']
            if RiskParameters.objects.filter(tenant=tenant, parameter_identity=pep_parameter_identity).values():

                pep_risk = RiskParameters.objects.filter(tenant=tenant,
                                                         parameter_identity=pep_parameter_identity).values().first()[
                    'risk_score']
                pep_risk_rating = calculate_pep_risk(pep_risk)
                # check_list=["Medium Risk","High Risk","Extreme Risk"]
                # pep_check = ""
                # if pep_risk_rating not in check_list:
                #     pep_check="N"
                # else:
                #     pep_check="Y"

            else:
                raise ValidationError("PEP parameter not found")

            adverse_media_parameter_identity = map_adverse_media(clarify_check_result["adverseMedia"])
            # adverse_media_parameter_identity=corrected_data['adverse_media']

            if RiskParameters.objects.filter(tenant=tenant,
                                             parameter_identity=adverse_media_parameter_identity).values():
                adverse_media_risk = RiskParameters.objects.filter(tenant=tenant,
                                                                   parameter_identity=adverse_media_parameter_identity).values().first()[
                    'risk_score']
                adverse_media_risk_rating = calculate_adverse_media_risk(adverse_media_risk)
            else:
                raise ValidationError("Adverse Media parameter not found")

            screening_status_parameter_identity = map_screening_status(clarify_check_result["screeningStatus"])
            # screening_status_parameter_identity=corrected_data['screening_status']
            if RiskParameters.objects.filter(tenant=tenant,
                                             parameter_identity=screening_status_parameter_identity).values():

                screening_status_risk = RiskParameters.objects.filter(tenant=tenant,
                                                                      parameter_identity=screening_status_parameter_identity).values().first()[
                    'risk_score']
                if screening_status_parameter_identity in ["SS_1"]:
                    screening_status_risk_rating = calculate_screening_status_risk_one(screening_status_risk)
                else:
                    screening_status_risk_rating = calculate_screening_status_risk_two(screening_status_risk)
            else:
                raise ValidationError("Screening Status parameter not found")

            # share_holding_parameter_identity=corrected_data['share_holding']
            # if RiskParameters.objects.filter(tenant=tenant,parameter_identity=share_holding_parameter_identity).values():

            #     share_holding_risk = RiskParameters.objects.filter(tenant=tenant,parameter_identity=share_holding_parameter_identity).values().first()['risk_score']
            #     share_holding_risk_rating=calculate_share_holding_risk(share_holding_risk)
            # else:
            #     raise ValidationError("Share Holding parameter not found")

            total_risk_score = customer_acquisition_risk + purpose_of_account_opening_risk + country_risk + residential_status_risk + nature_of_business_risk + preferred_transaction_mode_risk + monthly_average_turnover_risk + pep_risk + adverse_media_risk + screening_status_risk
            total_risk_score_rating = calculate_total_risk_score_rating(total_risk_score)

            risk_control_requirement = calculate_risk_control_requirement(total_risk_score_rating)

            resp = {
                "table_data": [
                    {
                        "risk_assessment_parameter": "Method of Customer Acquisition",
                        "score": str(customer_acquisition_risk),
                        "comment": customer_acquisition_risk_rating
                    },
                    {
                        "risk_assessment_parameter": "Purpose of Account Opening",
                        "score": str(purpose_of_account_opening_risk),
                        "comment": purpose_of_account_opening_risk_rating
                    },
                    {
                        "risk_assessment_parameter": "Country Risk",
                        "score": str(country_risk),
                        "comment": country_risk_rating
                    },
                    {
                        "risk_assessment_parameter": "Residential Status",
                        "score": str(residential_status_risk),
                        "comment": residential_status_risk_rating
                    },
                    {
                        "risk_assessment_parameter": "Nature of Business",
                        "score": str(nature_of_business_risk),
                        "comment": nature_of_business_risk_rating
                    },
                    {
                        "risk_assessment_parameter": "Preferred Transaction Mode",
                        "score": str(preferred_transaction_mode_risk),
                        "comment": preferred_transaction_mode_risk_rating
                    },
                    {
                        "risk_assessment_parameter": "Monthly Average Turnover",
                        "score": str(monthly_average_turnover_risk),
                        "comment": monthly_average_turnover_risk_rating
                    },
                    {
                        "risk_assessment_parameter": "PEP",
                        "score": str(pep_risk),
                        "comment": pep_risk_rating
                    },
                    {
                        "risk_assessment_parameter": "Adverse Media",
                        "score": str(adverse_media_risk),
                        "comment": adverse_media_risk_rating
                    },
                    {
                        "risk_assessment_parameter": "Screening Status",
                        "score": str(screening_status_risk),
                        "comment": screening_status_risk_rating
                    },
                    {
                        "risk_assessment_parameter": "Total Risk Score",
                        "score": str(total_risk_score),
                        "comment": total_risk_score_rating
                    },
                    {
                        "risk_assessment_parameter": "Risk Control Requirement",
                        "score": str(total_risk_score_rating),
                        "comment": risk_control_requirement
                    }
                ],
                "final_risk_rating": total_risk_score_rating

            }
            logger.info(f"Risk Assessment Response : {json.dumps(data, indent=4)}")
            logger.info(f"Risk Assessment Response : {json.dumps(resp, indent=4)}")

            return resp

    except ValidationError as e:
        logger.exception(f"Validation Error is {e}")
        return {"status": "risk calculation failed", "message": str(e)}
    except Exception as e:
        logger.exception(f"Exception is {e}")
        return {"status": "risk calculation failed", "message": str(e)}
