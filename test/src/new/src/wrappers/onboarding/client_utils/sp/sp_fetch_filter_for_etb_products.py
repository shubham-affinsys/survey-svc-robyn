from rest_framework import status
from ....config.core_config import SUCCESS
from sp_onboarding.models import SPProductMapping
from lib.exception_handling import StandardException
import logging

logger = logging.getLogger(__name__)


def fetch_filter_for_sp_etb_products(onboarding_channel: str) -> dict:
    """
    The fetch_filter_for_sp_products function is used to fetch the filter for sp products.
    It takes onboarding_channel as a parameter and returns account_type,account_currency,account_turnover

    :param onboarding_channel:str: Filter the queryset
    :return: The list of account type, account currency and account turnover
    """
    key1 = "account_type"
    key2 = "account_currency"
    key3 = "account_turnover"
    key4 = "customer_nationality"

    account_type = {"id": key1,
                    "type": "radio",
                    "label": key1.title().replace('_', ' '),
                    "defaultValue": '',
                    "children": []}
    account_currency = {"id": key2,
                        "type": "radio",
                        "label": key2.title().replace('_', ' '),
                        "defaultValue": '',
                        "children": []}
    account_turnover = {"id": key3,
                        "type": "radio",
                        "label": key3.title().replace('_', ' '),
                        "defaultValue": '',
                        "children": []}
    customer_nationality = {"id": key4,
                            "type": "radio",
                            "label": key4.title().replace('_', ' '),
                            "defaultValue": '',
                            "children": []}
    try:
        queryset = SPProductMapping.objects.filter(product_channel=onboarding_channel).values()

        account_type_filter_list = queryset.filter().values(key1).distinct()
        for i in account_type_filter_list:
            if i[key1]:
                account_type["children"].append({"id": i[key1], "label": i[key1].title()})

        account_currency_filter_list = queryset.filter().values(key2).distinct()
        for i in account_currency_filter_list:
            if i[key2]:
                account_currency["children"].append({"id": i[key2], "label": i[key2].upper()})

        account_turnover_filter_list = queryset.filter().values(key3).distinct()
        for i in account_turnover_filter_list:
            if i[key3]:
                account_turnover["children"].append({"id": i[key3], "label": i[key3].title()})

        customer_nationality_filter_list = queryset.filter().values(key4).distinct()
        for i in customer_nationality_filter_list:
            if i[key4]:
                customer_nationality["children"].append({"id": i[key4], "label": i[key4].title()})

        return {"status": SUCCESS, "result": [account_type, account_currency, account_turnover, customer_nationality]}

    except SPProductMapping.DoesNotExist as e:
        logger.exception(f"Exception (fetch_filter_for_sp_products) -> SPProductMapping.DoesNotExist: {e}")
        raise StandardException(code='ER-P001', status_code=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        logger.exception(f"Exception (Exception) -> SPProductMapping.DoesNotExist: {e}")
        raise StandardException(code='ER-P001', status_code=status.HTTP_400_BAD_REQUEST)
