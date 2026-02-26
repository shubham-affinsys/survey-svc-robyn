import importlib
import logging
from ..onboarding.v1_create_subapplication import create_subapplication
from onboarding.helpers.v1.subapplication_utils import delete_allsubapps_for_app


logger = logging.getLogger(__name__)

def create_subapps_for_joint(
        primary_applicant_data: dict,
        table_data: list,
        identity: dict,
        headers: dict,
        query_params: dict,
        account_preferences: dict,
        parent_ref: str,
        product_key: str,
        product_name: str,
        target: str = "ntb",
        onboarding_channel: str = "Staff",
        parent_type: str = "joint",
        ):
    tenant = identity.get("tenant", "")
    subapps = []
    logger.info("STARTING DELETE ALL SUBAPPS FOR APP")
    res = delete_allsubapps_for_app(parent_ref=parent_ref, tenant=tenant)
    logger.info(f"FINISHED DELETE ALL SUBAPPS FOR APP result ---> {res}")
    if not primary_applicant_data or not isinstance(primary_applicant_data, dict):
        logger.warning("Primary applicant data is missing or not a dictionary, skipping subapplication creation.")
        return []
    else:
        logger.info(f"Primary applicant data: {primary_applicant_data}")
        primary_first_name = primary_applicant_data.get("primary_first_name").get("value", "")
        primary_last_name = primary_applicant_data.get("primary_last_name").get("value", "")
        payload = {
            "parent_reference": parent_ref,
            "additional_keys": {
                "applicant_type": "Primary",
                "customer_name": f"{primary_first_name} {primary_last_name}",
                "sol_id": primary_applicant_data.get("branch_selection", {}).get("value", {}).get("value", "")
            },
            "application_type": "joint",
            "target": primary_applicant_data.get('customer_type', {}).get('value', "ntb") or "ntb",
            "customer_type": primary_applicant_data.get('customer_type', {}).get('value', "ntb") or "ntb",
            "product_key": product_key,
            "product_name": product_name,
            "queue_code": "QAMEND",
            "onboarding_channel": onboarding_channel,
            "parent_type": parent_type,
            "common_data": {
                "customer_details": {
                    "email_id": primary_applicant_data.get("email_primary_id").get("value", ""),
                    "first_name": primary_applicant_data.get("primary_first_name").get("value", ""),
                    "middle_name": primary_applicant_data.get("primary_middle_name").get("value", ""),
                    "last_name": primary_applicant_data.get("primary_last_name").get("value", ""),
                    "phone_number": primary_applicant_data.get("phone_no_primary").get("value", ""),
                    "customer_type": primary_applicant_data.get("primary_customer_type", {}).get("value", "") or "ntb",
                    "primary_id_type": primary_applicant_data.get("main_id_type").get("value", {}).get("label", ""),
                    "primary_id_type_api_value": primary_applicant_data.get("main_id_type").get("value", {}).get("value", ""),
                    "primary_id_number": primary_applicant_data.get("nid_no_primary").get("value", "") or primary_applicant_data.get("passport_id_no_primary").get("value", ""),
                    "primary_id_serial_number": primary_applicant_data.get("nid_serial_no_primary").get("value", ""),
                    "passport_date_of_issue": primary_applicant_data.get("passport_issue_date", {}).get("value", ""),
                    "passport_expiry_date": primary_applicant_data.get("passport_date_of_expiry", {}).get("value", ""),
                    "passport_country_of_issue_label": primary_applicant_data.get("passport_country_primary", {}).get("value", {}).get("label", ""),
                    "passport_country_of_issue_api_value": primary_applicant_data.get("passport_country_primary", {}).get("value", {}).get("value", ""),
                },
                "method_of_customer_acquisition": primary_applicant_data.get("method_of_customer_acquisition", {}).get("value", {}).get("value", ""),
                "preferred_transaction_mode": account_preferences.get("preferred_transacting_mode").get("value", {}).get("value", ""),
            }
        }
        logger.info(f"Creating Primary subapplication with payload: {payload}")

        try:
            create_subapplication(body=payload, headers=headers, identity=identity, query_params=query_params)
            subapps.append({
                "Customer Email": primary_applicant_data.get("email_primary_id").get("value", ""),
                "Applicant Type": "Primary",
                "status": "created"
            })
        except Exception as e:
            logger.error(f"Error creating subapplication for product {product_key}: {e}")
            subapps.append({
                "product_key": product_key,
                "status": "failed",
                "error": str(e)
            })
        
    if len(table_data) == 0:
        logger.warning("No table data found in account preferences.")
        return subapps
    for data in table_data:
        if not data or not isinstance(data, dict):
            logger.warning("Invalid data, skipping this entry.")
            continue
        payload = {
            "parent_reference": parent_ref,
            "additional_keys": {
                "applicant_type": "Secondary",
                "customer_name": data.get("customer_name", ""),
                "sol_id": primary_applicant_data.get("branch_selection", {}).get("value", {}).get("value", "")
            },
            "application_type": "joint",
            "queue_code": "QAMEND",
            "target": data.get('customer_type') or "ntb",
            "customer_type": data.get('customer_type') or "ntb",
            "product_key": product_key,
            "onboarding_channel": onboarding_channel,
            "parent_type": parent_type,
            "common_data": {
                "customer_details": data,
                "preferred_transaction_mode": account_preferences.get("preferred_transacting_mode").get("value", {}).get("value", ""),
                "method_of_customer_acquisition": primary_applicant_data.get("method_of_customer_acquisition", {}).get("value", {}).get("value", "")
            }
        }
        logger.info(f"Creating subapplication with payload: {payload}")
        try:
            create_subapplication(body=payload, headers=headers, identity=identity, query_params=query_params)
            subapps.append({
                "Customer Email": data.get('email_id', 'N/A'),
                "Applicant Type": "Secondary",
                "status": "created"
            })
        except Exception as e:
            logger.error(f"Error creating subapplication for product {product_key}: {e}")
            subapps.append({
                "product_key": product_key,
                "status": "failed",
                "error": str(e)
            })
    return subapps
    