from rest_framework import status
from lib.exception_handling import StandardException
from ....config.core_config import SUCCESS
from retail_onboaring.models import RetailProductMapping
import logging

logger = logging.getLogger(__name__)


def fetch_filter_for_retail_etb_products(onboarding_channel: str) -> dict:
    """
    The fetch_filter_for_retail_products function is used to fetch the filter for retail products.
    The function accepts onboarding channel as an argument and returns a list of filters.

    :param onboarding_channel:str: Fetch the filter for a particular onboarding channel
    :return: The list of filters for the retail product
    """
    # key1 = "account_type"
    # key2 = "retail_account_category"
    key3 = "account_currency"
    key4 = "retail_account_type"
    key5 = "customer_nationality"

    account_currency_filter = {"id": key3,
                               "type": "radio",
                               "label": key3.title().replace('_', ' '),
                               "defaultValue": '',
                               "children": []}
    retail_account_type_filter = {"id": key4,
                                  "type": "radio",
                                  "label": key4.title().replace('_', ' '),
                                  "defaultValue": '',
                                  "children": []}
    retail_customer_nationality_filter = {"id": key5,
                                          "type": "radio",
                                          "label": key5.title().replace('_', ' '),
                                          "defaultValue": '',
                                          "children": []}

    try:
        queryset = RetailProductMapping.objects.filter(product_channel=onboarding_channel).values()

        account_currency_filter_list = queryset.filter().values(key3).distinct()
        for i in account_currency_filter_list:
            if i[key3]:
                account_currency_filter["children"].append({"id": i[key3], "label": i[key3].upper()})

        retail_account_type_filter_list = queryset.filter().values(key4).distinct()
        for i in retail_account_type_filter_list:
            if i[key4]:
                retail_account_type_filter["children"].append({"id": i[key4], "label": i[key4].title()})

        retail_customer_nationality_filter_list = queryset.filter().values(key5).distinct()
        for i in retail_customer_nationality_filter_list:
            if i[key5]:
                retail_customer_nationality_filter["children"].append({"id": i[key5], "label": i[key5].title()})

        return {"status": SUCCESS, "result": [
                                              account_currency_filter,
                                              retail_account_type_filter,
                                              retail_customer_nationality_filter
                                              ]}

    except RetailProductMapping.DoesNotExist as e:
        logger.exception(f"Exception (fetch_filter_for_retail_products) -> RetailProductMapping.DoesNotExist: {e}")
        raise StandardException(code='ER-P001', status_code=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        logger.exception(f"Exception (Exception) -> RetailProductMapping.DoesNotExist: {e}")
        raise StandardException(code='ER-P001', status_code=status.HTTP_400_BAD_REQUEST)
