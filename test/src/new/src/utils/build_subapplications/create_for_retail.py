import importlib
import logging
from ..onboarding.v1_create_subapplication import create_subapplication
from onboarding.helpers.v1.subapplication_utils import construct_subapplication_query_with_advanced_filters
from onboarding.helpers.v1.subapplication_utils import delete_allsubapps_for_app
from onboarding.helpers.v1.subapplication_utils import filter_subapplication_data_by_statement

logger = logging.getLogger(__name__)


def create_subapps_for_retail(
        account_preferences: dict,
        identity: dict,
        headers: dict,
        query_params: dict,
        parent_ref: str,
        target: str = "ntb",
        onboarding_channel: str = "Staff",
        parent_type: str = "retail"
        ):
    """
    Create subapplications for retail accounts based on account preferences.

    :param account_preferences: Dictionary containing account preferences.
    :param identity: Dictionary containing user identity information.
    :param parent_ref: The reference of the parent application.
    :return: List of created subapplications.
    """
    tenant = identity.get("tenant", "")

    etb_products = account_preferences.get("etb_products", {}).get("value", [])

    if len(etb_products)==0:
        logger.warning("No ETB products found in account preferences.")
        return []
    
    logger.info("STARTING DELETE ALL SUBAPPS FOR APP")
    res = delete_allsubapps_for_app(parent_ref=parent_ref, tenant=tenant)
    logger.info(f"FINISHED DELETE ALL SUBAPPS FOR APP result ---> {res}")

    diaspora_currency = account_preferences.get("diaspora_currency",{}).get("value", {}).get("value", "")

    etb_mobile_banking = account_preferences.get("etb_mobile_banking", {}).get("value", [])

    etb_mobile_banking = [ prod['value'] for prod in etb_mobile_banking if prod.get('value') ]

    statement_preferences = account_preferences.get("etb_statement_preferences", {}).get("value", {}).get("value", "")

    sms_alerts = account_preferences.get("etb_sms_alerts", {}).get("value", [])
    sms_alerts = [ alert['value'] for alert in sms_alerts if alert.get('value') ]

    debit_card = account_preferences.get("etb_debit_card", {}).get("value", [])
    debit_card = [ card['value'] for card in debit_card if card.get('value') ]

    internet_banking = account_preferences.get("etb_internet_banking", {}).get("value", [])
    internet_banking = [ bank['value'] for bank in internet_banking if bank.get('value') ]

    daily_transaction_limit = account_preferences.get("etb_daily_transaction_limit", {}).get("value", "")

    cheque_book = account_preferences.get("etb_cheque_book", {}).get("value", [])
    cheque_book = [ book['value'] for book in cheque_book if book.get('value') ]

    number_of_leaves = account_preferences.get("etb_number_of_cheque_leaves", {}).get("value", {}).get("value", "")
    
    whizz_banking = account_preferences.get("etb_whizz_banking", {}).get("value", [])
    whizz_banking = [ bank['value'] for bank in whizz_banking if bank.get('value') ]
    
    preferred_code = account_preferences.get("etb_preferred_code", {}).get("value", "")

    subapps = []
    logger.info(f"ETB PRODUCTS: {etb_products}")
    logger.info(f"DIASPORA CURRENCY: {diaspora_currency}")
    logger.info(f"ETB MOBILE BANKING: {etb_mobile_banking}")
    logger.info(f"STATEMENT PREFERENCES: {statement_preferences}")
    logger.info(f"SMS ALERTS: {sms_alerts}")
    logger.info(f"DEBIT CARD: {debit_card}")
    logger.info(f"INTERNET BANKING: {internet_banking}")
    logger.info(f"DAILY TRANSACTION LIMIT: {daily_transaction_limit}")
    logger.info(f"CHEQUE BOOK: {cheque_book}")
    logger.info(f"NUMBER OF LEAVES: {number_of_leaves}")
    logger.info(f"WHIZZ BANKING: {whizz_banking}")
    logger.info(f"PREFERRED CODE: {preferred_code}")

    for product in etb_products:
        product_key = product.get("value")
        if not product_key:
            continue
        logger.info(f"PRODUCT KEY: {product_key}")
        payload = {
            "parent_reference": parent_ref,
            "application_type": "retail",
            "target": target,
            "queue_name": "Pending",
            "queue_code": "SUBAPPLICATIONS",
            "onboarding_channel": onboarding_channel,
            "product_key": product_key,
            "parent_type": parent_type,
            "additional_keys": {
                "diaspora_currency": diaspora_currency if product_key == "RT080" else "",
                "mobile_banking": product_key in etb_mobile_banking,
                "statement_preferences": product_key in statement_preferences,
                "sms_alerts": product_key in sms_alerts,
                "debit_card": product_key in debit_card,
                "internet_banking": product_key in internet_banking,
                "daily_transaction_limit": daily_transaction_limit,
                "cheque_book": product_key in cheque_book,
                "number_of_leaves": number_of_leaves,
                "whizz_banking": product_key in whizz_banking,
                "preferred_code": preferred_code
            }
        }
        try:
            create_subapplication(body=payload, headers=headers, identity=identity, query_params=query_params)
            subapps.append({
                "product_key": product_key,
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

            

    
    
