import logging
from datetime import datetime
logger = logging.getLogger(__name__)

def get_payload_for_profile(subapp_dict, product_details, identity):
    """
    Build payload for profile service from loan subapp and product details.

    Args:
        subapp_dict (dict): Sub-application data dictionary
        product_details (dict): Loan product metadata dictionary
        identity (dict): Authentication data (contains user_id, provider, etc.)

    Returns:
        dict: Payload with `data`, `auth`, and `tenant` keys
    """
    try:
        loan_data = {
            "loan_reference_number": subapp_dict.get("internal_reference", "default_loan_ref"),
            "loan_product_type": product_details.get("product_metadata", {}).get("loan_type", ""),
            "loan_sanctioned_amount": subapp_dict.get("common_data", {}).get("loan_amount"),
            "currency": subapp_dict.get("common_data", {}).get("loan_currency"),
            "status": "APPROVED",
            "value_date": subapp_dict.get("common_data", {}).get("value_date", "") or "2025-07-11",
            "maturity_date": subapp_dict.get("common_data", {}).get("maturity_date", "") or "2025-12-11",
        }
        # logger.info(f"IDENTITY ---> {identity}")
        auth = {
            "user_id": identity.get("request_by_uuid", ""),
            "provider": identity.get("provider", "internal-provider"),
        }

        tenant = subapp_dict.get("tenant", "bbloandev")

        payload = {
            "data": loan_data,
            "auth": auth,
            "tenant": tenant,
        }

        logger.info(f"Generated profile payload: {payload}")
        return payload

    except Exception as e:
        logger.exception(f"Error building payload for profile: {e}")