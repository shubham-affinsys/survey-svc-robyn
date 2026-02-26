import logging
from retail_onboarding.models import RetailProductMapping
from ..client_utils.retail.date_utils import convert_date_to_yyyy_mm_dd, convert_date_to_yyyy_mm_dd_t_00, \
    convert_date_to_dd_mm_yyyy
from .minio_to_base64 import convert_minio_to_base64
from ...client_api_wrappers.wrappers.get_collective_details import (get_document_details,
                                                                    get_address_details,
                                                                    get_contact_details, get_is_nre, fetch_secure_id)
from ...utils import fetch_signature_link

logger = logging.getLogger(__name__)


def create_retail_cif_payload_wrapper(data: dict, additional_data: dict, application_data: dict, submit_by) -> dict:
        product_key = application_data["product_id"]
        obj = RetailProductMapping.objects.filter(product_key=product_key).values().first()
        scheme_code = obj["scheme_code"]
        scheme_type = obj["scheme_type"]
        gl_subhead_code = obj["gl_subhead_code"]
        # account_currency = obj["account_currency"]
        # logger.info(f"Selected currency from the product as :{account_currency}")
        nre_indicator = get_is_nre(data.get("personal_information", {}).get("non_resident_indicator", {}).get("value", {}).get("value",""))
        logger.info(f"nre_indicator-->{nre_indicator}")
        logger.info(f"data-->{data}")
        lookup_type = get_is_nre(data.get("personal_information", {}).get("lookup_type", {}).get("value", {}).get("value",""))
        logger.info(f"lookup_type----->{lookup_type}")
        id_number = get_is_nre(data.get("personal_information", {}).get("id_number", {}).get("value",""))
        logger.info(f"id_number----->{id_number}")
        tax_tpin = get_is_nre(data.get("personal_information", {}).get("tax_tpin", {}).get("value",""))
        logger.info(f"tax_tpin----->{tax_tpin}")
        payload = {
            "request_id": "CIFACCSIGN",
            "customerId": "",
            "customerType": "RETAIL",
            "salutation": data["personal_information"]["title"]["value"]["value"],
            "first_name": data["personal_information"]["first_name"]["value"],
            "middle_name": data["personal_information"]["middle_name"]["value"],
            "last_name": data["personal_information"]["last_name"]["value"],
            "short_name": data["personal_information"]["short_name"]["value"],
            "preferred_name": data["personal_information"]["preferred_name"]["value"],
            "guardian_name": data.get("personal_information", {}).get("guardian_name", {}).get("value", ""),
            "guardian_code": data.get("personal_information", {}).get("guardian_code", {}).get("value", {}).get("value", ""),
            "guardian_rel_type": data.get("personal_information", {}).get("guardian_rel_type", {}).get("value", {}).get("value", ""),
            "guardian_cif_id": data.get("personal_information", {}).get("guardian_cif", {}).get("value", ""),
            "is_minor": data["personal_information"]["minor_indicator"]["value"]["value"],
            "date_of_birth": convert_date_to_yyyy_mm_dd(data["personal_information"]["date_of_birth"]["value"]),
            "health_code": data.get("risk_assessment", {}).get("health_code", {}).get("value", {}).get("value", ""),
            # "secure_id": fetch_secure_id(lookup_type, id_number, tax_tpin),
            "secure_id": data.get("personal_information", {}).get("tax_tpin", {}).get("value", ""),
            "foreign_tax": "N",# data.get("income_information", {}).get("foreign_acc_tax_reporting", {}).get("value", {}).get("value", ""),
            "date_of_joining":  convert_date_to_dd_mm_yyyy(data["income_information"]["date_of_joining"]["value"]),
            "pref_mobile_alert_type": data.get("account_preference", {}).get("preferred_mobile_type_alerts", {}).get("value", {}).get("value", ""),
            "residing_country": data.get("personal_information", {}).get("country_of_residence", {}).get("value", {}).get("value", ""),
            "class": data.get("personal_information", {}).get("tax_class", {}).get("value", {}).get("value", ""),
            "section": data.get("personal_information", {}).get("tax_section", {}).get("value", {}).get("value", ""),
            "rm_code": data.get("account_preference", {}).get("rm_code", {}).get("value",{}).get("value", ""),
            "gender": data["personal_information"]["gender"]["value"]["value"],
            "is_non_resident": nre_indicator,
            "nationality": data["personal_information"]["nationality"]["value"]["value"],
            "primary_sol_id": data["contact_information"]["primary_sol_id"]["value"]["value"],
            "qualification": "",  # todo fill this
            "occupation": data["income_information"]["occupation_legal"]["value"]["value"],
            "base_currency": data.get("account_preference", {}).get("application_currency", {}).get("value",{}).get("value", ""),
            "segment": data["income_information"]["segment"]["value"]["value"],
            "subsegment": data["income_information"]["subsegment"]["value"]["value"],
            "marital_status": data["personal_information"]["marital_status"]["value"]["value"],
            "is_staff": data["personal_information"]["staff_indicator"]["value"]["value"],
            "employment_id": data.get("income_information", {}).get("employee_id", {}).get("value", ""),
            "risk_rating": additional_data["risk_return_object"]["final_risk_rating"],
            "employment_type": data["income_information"]["employment_type"]["value"]["value"],
            "relationship_manager_id": data["account_preference"]["relationship_manager_id"]["value"]["value"],
            "sector": data["income_information"]["sector"]["value"]["value"],
            "subsector": data["income_information"]["sub_sector"]["value"]["value"],
            "employer_name": data["income_information"]["employee_name"]["value"],
            "nature_of_income": data.get("income_information", {}).get("nature_of_income", {}).get("value", {}).get("value", ""),
            "source_of_income": data.get("income_information", {}).get("source_income", {}).get("value", {}).get("value", ""),
            "address": get_address_details(data),
            "contact": get_contact_details(data),
            "documents": get_document_details(data),
            "scheme_code": scheme_code,
            "scheme_type": scheme_type,
            "gl_sub_head_code": gl_subhead_code,
            "account_currency":  data.get("account_preference", {}).get("application_currency", {}).get("value",{}).get("value", ""),
            "relPartyCode": "",  # todo fill this
            "signature_base64": convert_minio_to_base64(fetch_signature_link(data)),
            "delivery_of_statement": data.get("account_preference", {}).get("delivery_of_statement", {}).get("value",{}).get("value", ""),
            "delivery_channel": data.get("account_preference", {}).get("delivery_channel", {}).get("value", {}).get("value", ""),
            "delivery_frequency": data.get("account_preference", {}).get("delivery_frequency", {}).get("value", {}).get("value", ""),
            "avail_inland_finance": "", #todo data["income_information"]["avail_inland_finance"]["value"]["value"]
            "native_language_code":"INFENG", # todo data["account_preference"]["native_language_code"]["value"]["value"],
            "alert_required": data.get("account_preference", {}).get("alert_required", {}).get("value", {}).get("value",""),
            "enable_internet_banking": data.get("account_preference", {}).get("enable_internet_banking", {}).get("value", {}).get("value", ""),
            "enable_ussd": data.get("account_preference", {}).get("ussd", {}).get("value", {}).get("value", ""),
            "enable_mobile_app": data.get("account_preference", {}).get("mobile_app", {}).get("value", {}).get("value",""),
            "purge_allowed": data.get("income_information", {}).get("purge_allowed", {}).get("value", {}).get("value",""),
            "assert_classification_control": data.get("income_information", {}).get("assert_classification_control",
                                                                                    {}).get("value", {}).get("value", ""),
            "preferential_expiry_date": "2099-12-31T00:00:00.000",
            "enable_crm_alerts": data.get("account_preference", {}).get("enable_crm_alerts", {}).get("value", {}).get(
                "value", ""),
            "pep_indicator": data.get("risk_assessment", {}).get("pep_indicator", {}).get("value", {}).get("value", ""),
            "non_resident_country_type": data.get("personal_information", {}).get("non_resident_indicator", {}).get("value", {}).get("value", ""),
            "income_frequency": data.get("income_information", {}).get("income_frequency", {}).get("value", {}).get("value", ""),
            "employment_period": data.get("income_information", {}).get("employment_period", {}).get("value", ""),
            "employer_address": data.get("income_information", {}).get("employer_address", {}).get("value", ""),
            "region": data.get("personal_information", {}).get("region", {}).get("value", {}).get("value", ""),
            "language": "INFENG",
            "alert_channel": data.get("account_preference", {}).get("alert_channel", {}).get("value", {}).get("value",""),
            "staff_id": data.get("personal_information", {}).get("staff_id", {}).get("value", {}).get("value", ""),
            "income_amount": data.get("income_information", {}).get("gross_income", {}).get("value", ""),
            "income_currency": data["income_information"]["income_currency"]["value"]["value"],
            "identification_type": data["personal_information"]["id_type"]["value"]["value"],
            "turned_non_resident_on": convert_date_to_yyyy_mm_dd(data["personal_information"]["turned_non_resident_on"]["value"]),
            "occupation_legal": data["income_information"]["occupation_legal"]["value"]["value"],
            "maker_id": application_data["created_by"],
            "verifier_id": submit_by,
            "cob_application_id": application_data["external_reference"],
            "risk_profile_score": additional_data["risk_return_object"]["overall_risk_score"],
            "pep_description": data.get("risk_assessment", {}).get("pep_officer", {}).get("value", {}).get("value", "")
        }

        return payload

