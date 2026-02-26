from ..external_api.config.journey_config import TIME_STAMP
from onboarding.helpers.v1.product_utils import retrieve_product_helper
import pytz
from datetime import datetime

def get_common_payload(application_dict, identity, last_action="EDIT"):
     payload = {
        "tenant": identity['tenant'],
        "internal_reference": application_dict.get("internal_reference", ""),
        "external_reference": application_dict.get("external_reference", ""),
        "version_no": application_dict.get("version_no", ""),
        "customer_type": application_dict.get("customer_type", "ntb"),
        "application_type": application_dict.get("application_type", "retail"),
        "queue_code": application_dict.get("queue_code", "QAMEND"),
        "last_action": last_action,
        "last_action_performed_by": identity['request_by_username'],
        "last_action_by_provider": identity['provider'],
        "last_action_performed_by_uuid": identity['request_by_uuid'],
        "last_action_perform_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
        "last_modified_by_uuid": identity['request_by_uuid'],
        "last_modified_by": identity['request_by_username'],
        "last_modified_by_provider": identity['provider'],
        "last_modified_timestamp": datetime.now(pytz.timezone(TIME_STAMP)),
        "product_id": application_dict.get("product_key", ""),
    }
     return payload

def get_onboard_payload_for_otp_verification(application_dict, updated_screen_data, identity):
    payload = get_common_payload(application_dict, identity=identity)
    payload['primary_contact_number']= updated_screen_data.get("otp_verification", {}).get("phone_number", {}).get("value", "")
    payload['primary_email_address'] = updated_screen_data.get("otp_verification", {}).get("email_id", {}).get("value", "")
    return payload

def get_onboard_payload_for_personal_info(application_dict, updated_screen_data, identity):
    payload = get_common_payload(application_dict, identity=identity)
    payload['first_name'] = updated_screen_data.get("personal_info", {}).get("first_name", {}).get("value", "")
    payload['middle_name'] = ""
    payload['last_name'] = ""
    payload['salutation'] = updated_screen_data.get("personal_info", {}).get("select_salutation", {}).get("value", {}).get("label", "")
    payload['preferred_id_type'] = updated_screen_data.get("personal_info", {}).get("primary_id_type", {}).get("value", {}).get("label", "")
    payload['preferred_id_number'] = updated_screen_data.get("personal_info", {}).get("id_number", {}).get("value", "")
    payload['dob'] = updated_screen_data.get("personal_info", {}).get("date_of_birth", {}).get("value", "")
    payload['place_of_birth'] = updated_screen_data.get("personal_info", {}).get("place_of_birth", {}).get("value", "")
    payload['nationality'] = updated_screen_data.get("personal_info", {}).get("nationality", {}).get("value", {}).get("label", "")
    payload['gender'] = updated_screen_data.get("personal_info", {}).get("gender", {}).get("value", {}).get("label", "")
    payload['family_marital_status'] = updated_screen_data.get("personal_info", {}).get("family_status", {}).get("value", {}).get("label", "")
    payload['data'] = {
        "branch": updated_screen_data.get("personal_info", {}).get("branch", {}).get("value", {}).get("label", ""),
        "education_level": updated_screen_data.get("personal_info", {}).get("education_level", {}).get("value", {}).get("label", ""),
        "illiterate_status": updated_screen_data.get("personal_info", {}).get("illiterate_status", {}).get("value", ""),
        "non_resident_status": updated_screen_data.get("personal_info", {}).get("non_resident_status", {}).get("value", {}).get("label", ""),
        "person_with_disability": updated_screen_data.get("personal_info", {}).get("person_with_disability", {}).get("value", {}).get("label", ""),
    }
    return payload

def get_onboard_payload_application_create(application_dict, updated_screen_data, identity):
    payload = get_common_payload(application_dict, identity=identity, last_action="CREATE")
    product_details = retrieve_product_helper(product_key=application_dict.get("product_key", ""), tenant=identity['tenant'])
    payload['product_name'] = product_details.get("product_name", "")
    payload['onboarding_channel'] = product_details.get("product_channel", "Staff")
    payload['account_type']= "loans"
    payload['product_category'] = product_details.get("product_metadata", {}).get("product_category", "Retail")
    payload['application_category'] = application_dict.get("application_type", "retail")
    payload['loan_currency'] = product_details.get("product_metadata", {}).get("account_currency", "USD")

    return payload


def get_onboard_payload_application_submit(application_dict, identity):
    payload = get_common_payload(application_dict, identity=identity, last_action="SUBMIT")
    payload['submit_by_uuid'] = identity['request_by_uuid']
    payload['submit_by'] = identity['request_by_username']
    payload['submit_by_provider'] = identity['provider']
    payload['submit_timestamp'] = datetime.now(pytz.timezone(TIME_STAMP))
    payload['submmit_status'] = "submitted"
    payload['queue_code'] = application_dict.get("queue_code")
    payload['queue_name'] = application_dict.get("queue_name")

    return payload

def get_onboard_payload_for_address_information(application_dict, updated_screen_data, identity):
    payload = get_common_payload(application_dict, identity=identity)
    address_info = updated_screen_data.get("address_information", {})
    
    payload['data'] = {
        "postal_address_line1": address_info.get("postal_address_line1", {}).get("value", ""),
        "postal_address_line2": address_info.get("postal_address_line2", {}).get("value", ""),
        "postal_address_line3": address_info.get("postal_address_line3", {}).get("value", ""),
        "postal_city": address_info.get("postal_address_town", {}).get("value", ""),
        "postal_address_postal_code": address_info.get("postal_address_postal_code", {}).get("value", ""),
        "physical_address_line1": address_info.get("physical_address_line1", {}).get("value", ""),
        "physical_address_line2": address_info.get("physical_address_line2", {}).get("value", ""),
        "physical_address_line3": address_info.get("physical_address_line3", {}).get("value", ""),
        "physical_city": address_info.get("physical_address_town", {}).get("value", ""),
        "physical_address_postal_code": address_info.get("physical_address_postal_code", {}).get("value", ""),
    }

    return payload

def get_onboard_payload_for_income_information(application_dict, updated_screen_data, identity):
    payload = get_common_payload(application_dict, identity=identity)
    income_info = updated_screen_data.get("income_and_employment_details", {})

    payload['data'] = {
        "occupation": income_info.get("occupation_legal").get("value", {}).get("label", ""),
        "source_of_income": income_info.get("source_income").get("value", {}).get("label", ""),
        "gross_income": income_info.get("gross_income").get("value", ""),
        "employment_type": income_info.get("employment_type").get("value", {}).get("label", ""),
        "employer_name": income_info.get("employer_name").get("value", ""),
        "date_of_joining": income_info.get("date_of_joining").get("value", ""),
        "foreign_account_tax_reporting": income_info.get("foreign_acc_tax_reporting").get("value", {}).get("label", ""),
    }

    return payload

def get_onboard_payload_application_route(application_dict, identity):
    payload = get_common_payload(application_dict, identity=identity, last_action="ROUTE")
    payload['queue_code'] = application_dict.get("queue_code")
    payload['queue_name'] = application_dict.get("queue_name")

    if application_dict.get("queue_code") == "QREJECT":
        payload['rejected_by_uuid'] = identity['request_by_uuid']
        payload['rejected_by'] = identity['request_by_username']
        payload['rejected_by_provider'] = identity['provider']
        payload['rejected_timestamp'] = datetime.now(pytz.timezone(TIME_STAMP))
        payload['application_status'] = "rejected"
    elif application_dict.get("queue_code") == "QSUCCESS":
        payload['application_status'] = 'success'

    return payload
    
    
def get_onboard_payload_for_credit_score(application_dict, updated_screen_data, identity):
    payload = get_common_payload(application_dict, identity=identity)
    credit_score_info = updated_screen_data.get("corporate_credit_scoring", {})
    payload['data'] = {
        "ccs_total_weight": credit_score_info.get("css_total_weight", {}).get("value", ""),
        "ccs_total_score": credit_score_info.get("css_total_score", {}).get("value", ""),
        "ccs_normalized_score": credit_score_info.get("css_normalized_score", {}).get("value", ""),
    }

    return payload

def get_onboard_payload_for_risk_screen(application_dict, updated_screen_data, identity):
    payload = get_common_payload(application_dict, identity=identity)
    risk_screen_info = updated_screen_data.get("risk_score", {})

    payload['data'] = {
        "risk_score" : risk_screen_info.get("risk_score", {}).get("value", ""),
        "risk_rating" : risk_screen_info.get("risk_rating", {}).get("value", {})
    }

    return payload