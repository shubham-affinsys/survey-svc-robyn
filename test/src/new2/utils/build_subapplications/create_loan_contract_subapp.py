import importlib
import logging
from onboarding.helpers.v1.product_utils import retrieve_product_helper
from ..onboarding.v1_create_subapplication import create_subapplication


logger = logging.getLogger(__name__)

def create_loan_contract_subapplication(headers: dict, body: dict, identity: dict, query_params: dict, application_dict: dict):
    """
    Create a loan contract subapplication based on the provided application data.

    :param headers: Dictionary containing request headers.
    :param body: Dictionary containing the request body.
    :param identity: Dictionary containing user identity information.
    :param query_params: Dictionary containing query parameters.
    :param application_dict: Dictionary containing application data.
    :return: The created subapplication or an error message.
    """
    logger.info("loan Application data ---- %s", application_dict)
    product_key = application_dict.get("product_key", "")
    tenant = identity['tenant']
    product = retrieve_product_helper(product_key=product_key, tenant=tenant)
    common_data = application_dict.get("common_data", {})
    common_data.update({
        "loan_currency": product.get("product_metadata", {}).get("account_currency", "USD"),
        "day_count_convention": application_dict.get("data", {}).get("loan_terms", {}).get("day_count_convention", {}).get("value", {}).get("value", ""),
        "drawdown_acc_num": application_dict.get("data", {}).get("loan_terms", {}).get("drawdown_account", {}).get("value", {}).get("value", ""),
        "drawdown_account_type": application_dict.get("data", {}).get("loan_terms", {}).get("drawdown_account_type", {}).get("value", {}).get("value", ""),
        "interest_repayment_account": application_dict.get("data", {}).get("loan_terms", {}).get("interest_repayment_account", {}).get("value", {}).get("value", ""),
        "principal_repayment_account": application_dict.get("data", {}).get("loan_terms", {}).get("principal_repayment_account", {}).get("value", {}).get("value", ""),
        "penalty_interest_repayment_account": application_dict.get("data", {}).get("loan_terms", {}).get("penalty_interest_repayment_account", {}).get("value", {}).get("value", ""),
        "penalty_principal_repayment_account": application_dict.get("data", {}).get("loan_terms", {}).get("penalty_principal_repayment_account", {}).get("value", {}).get("value", ""),
        "loan_fees_payment_account": application_dict.get("data", {}).get("loan_terms", {}).get("loan_fees_payment_account", {}).get("value", {}).get("value", ""),
        "rounding_method": product.get("product_metadata", {}).get("processing_rules", {}).get("rounding_method", ""),
        "annual_interest_rate": float(application_dict.get("data", {}).get("loan_terms", {}).get("interest_rate", {}).get("value", "")) if application_dict.get("data", {}).get("loan_terms", {}).get("interest_rate", {}).get("value", "") else 0.0,
        "interest_rate": float(application_dict.get("data", {}).get("loan_terms", {}).get("interest_rate", {}).get("value", "")) if application_dict.get("data", {}).get("loan_terms", {}).get("interest_rate", {}).get("value", "") else 0.0,
        "penalty_interest_rate": float(application_dict.get("data", {}).get("loan_terms", {}).get("penalty_interest_rate", {}).get("value", "")) if application_dict.get("data", {}).get("loan_terms", {}).get("penalty_interest_rate", {}).get("value", "") else 0.0,
        "penalty_principal_rate": float(application_dict.get("data", {}).get("loan_terms", {}).get("penalty_principal_rate", {}).get("value", "")) if application_dict.get("data", {}).get("loan_terms", {}).get("penalty_principal_rate", {}).get("value", "") else 0.0
    })

    logger.info(f"COMMON DATA CONSTRUCTED {common_data}")
    additional_keys = application_dict.get("additional_keys", {}) | {
        "profile_id": application_dict.get("additional_data", {}).get("profile_id", "")
    }
    body = {
        "parent_reference": application_dict.get("internal_reference"),
        "application_type": "loan_contract",
        "additional_data": application_dict.get("additional_data", {}),
        "target": application_dict.get('target', 'ntb'),
        "product_key": product_key,
        "additional_keys": additional_keys,
        "product_name": application_dict.get("product_name", ""),
        "common_data": common_data,
        "onboarding_channel": application_dict.get("onboarding_channel", "Staff"),
        "queue_code": "LCDRAFTED",
        "customer_type": application_dict.get("customer_type", "ntb"),
        "queue_name": "Drafted",
        "tenant": tenant
    }

    subapps = []
    try:
        subapp = create_subapplication(body=body, headers=headers, identity=identity, query_params=query_params)
        subapps.append(subapp)
    except Exception as e:
        logger.error(f"Error creating subapplication for product {product_key}: {e}")
        subapps.append({
            "product_key": product_key,
            "status": "failed",
            "error": str(e)
        })
    return subapps
    