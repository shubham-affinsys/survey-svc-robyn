from rest_framework import status
from ....config.application_config import DEFAULT_SP_ACCOUNT_TYPE, DEFAULT_SP_ACCOUNT_CURRENCY, DEFAULT_SP_ACCOUNT_TURNOVER, \
    DEFAULT_SP_CUSTOMER_NATIONALITY
from ....config.core_config import SUCCESS
from sp_onboarding.models import SPProductMapping
from lib.exception_handling import StandardException
import logging

logger = logging.getLogger(__name__)

try:
    from .....external_api.config.journey_config import CELERY_TASK_TENANT
except Exception as e:
    print(e)


def fetch_filter_for_sp_products(onboarding_channel: str) -> dict:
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
                           "valuesAllowed": {
                               "type": "static",
                               "fetchOptions": False,
                               "options": []
                           }
                           }
    
    account_currency = {"id": key2,
                               "type": "radio",
                               "label": key2.title().replace('_', ' '),
                               "defaultValue": '',
                               "valuesAllowed": {
                                   "type": "static",
                                   "fetchOptions": False,
                                   "options": []
                               }
                               }
    
    # account_turnover = {"id": key3,
    #                     "type": "radio",
    #                     "label": key3.title().replace('_', ' '),
    #                     "defaultValue": DEFAULT_SP_ACCOUNT_TURNOVER,
    #                     # "defaultValue": '',
    #                     "children": []}
    customer_nationality = {"id": key4,
                            "type": "radio",
                            "label": key4.title().replace('_', ' '),
                            "defaultValue": '',
                            "valuesAllowed": {
                            "type": "static",
                            "fetchOptions": False,
                            "options": []
                                          }
                                          }
    try:
        queryset = SPProductMapping.objects.filter(tenant=CELERY_TASK_TENANT,product_channel=onboarding_channel).values()

        account_type_filter_list = queryset.filter().values(key1).distinct()
        for i in account_type_filter_list:
            if i[key1]:
                account_type['valuesAllowed']["options"].append(
                    {"api_value": i[key1], "display_value": i[key1].title()})

        account_currency_filter_list = queryset.filter().values(key2).distinct()
        for i in account_currency_filter_list:
            if i[key2]:
                account_currency['valuesAllowed']["options"].append(
                    {"api_value": i[key2], "display_value": i[key2].title()})

        # account_turnover_filter_list = queryset.filter().values(key3).distinct()
        # for i in account_turnover_filter_list:
        #     if i[key3]:
        #         account_turnover["children"].append({"id": i[key3], "label": i[key3].title()})

        customer_nationality_filter_list = queryset.filter().values(key4).distinct()
        for i in customer_nationality_filter_list:
            if i[key4]:
                customer_nationality['valuesAllowed']["options"].append(
                    {"api_value": i[key4], "display_value": i[key4].title()})

        return {"status": SUCCESS, "result": [customer_nationality,account_type, account_currency]}

    except SPProductMapping.DoesNotExist as e:
        logger.exception(f"Exception (fetch_filter_for_sp_products) -> SPProductMapping.DoesNotExist: {e}")
        raise StandardException(code='ER-P001', status_code=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        logger.exception(f"Exception (Exception) -> SPProductMapping.DoesNotExist: {e}")
        raise StandardException(code='ER-P001', status_code=status.HTTP_400_BAD_REQUEST)
