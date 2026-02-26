import logging

from rest_framework import status
from retail_onboarding.models import RetailProductMapping

from lib.exception_handling import StandardException
from ....config.core_config import SUCCESS

logger = logging.getLogger(__name__)

try:
    from .....external_api.config.journey_config import CELERY_TASK_TENANT
except Exception as e:
    CELERY_TASK_TENANT = "hfc"
    print(e)

def fetch_filter_for_retail_products(onboarding_channel: str) -> dict:
    """
    The fetch_filter_for_retail_products function is used to fetch the filter for retail products.
    The function accepts onboarding channel as an argument and returns a list of filters.

    :param onboarding_channel:str: Fetch the filter for a particular onboarding channel
    :return: The list of filters for the retail product
    """
    logger.info(f"++++++++++++++++++++++++++++++Reached Product Filter++++++++++++++++++++++++++")
    key1 = "account_type"
    key2 = "retail_account_category"
    key3 = "account_currency"
    # key4 = "retail_account_type"
    key5 = "customer_nationality"
    # "label": key1.title().replace('_', ' ')

    account_type_filter = {"id": key1,
                           "type": "radio",
                           "label": "Customer Type",
                           "defaultValue": '',
                           "valuesAllowed": {
                               "type": "static",
                               "fetchOptions": False,
                               "options": []
                           }
                           }

    scheme_category_filter = {"id": key2,
                                      "type": "radio",
                                      "label": "Account Type",
                                      "defaultValue": '',
                                      "valuesAllowed": {
                                          "type": "static",
                                          "fetchOptions": False,
                                          "options": []
                                      }
                                      }
    account_currency_filter = {"id": key3,
                               "type": "radio",
                               "label": "Currencies",
                               "defaultValue": '',
                               "valuesAllowed": {
                                   "type": "static",
                                   "fetchOptions": False,
                                   "options": []
                               }
                               }
    # retail_account_type_filter = {"id": key4,
    #                               "type": "radio",
    #                               "label": key4.title().replace('_', ' '),
    #                               "defaultValue": '',
    #                               "valuesAllowed": {
    #                                   "type": "static",
    #                                   "fetchOptions": False,
    #                                   "options": []
    #                               }
    #                               }
    retail_customer_nationality_filter = {"id": key5,
                                          "type": "radio",
                                          "label": "Customer Type",
                                          "defaultValue": '',
                                          "valuesAllowed": {
                                              "type": "static",
                                              "fetchOptions": False,
                                              "options": []
                                          }
                                          }
    try:
        queryset = RetailProductMapping.objects.filter(tenant=CELERY_TASK_TENANT, product_channel=onboarding_channel).values()
        account_type_filter_list = queryset.filter().values(key1).distinct()
        for i in account_type_filter_list:
            if i[key1]:
                account_type_filter['valuesAllowed']["options"].append(
                    {"api_value": i[key1], "display_value": i[key1].title()})

        scheme_category_filter_list = queryset.filter().values(key2).distinct()
        logger.info(f"Scheme Category Filter List : {scheme_category_filter_list}")
        # for i in scheme_category_filter_list:
        #     if i[key2]:
        #         scheme_category_filter['valuesAllowed']["options"].append(
        #             {"api_value": i[key2], "display_value": i[key2].title()})


        desired_order = ["savings", "current"]
        sorted_list = sorted(
            scheme_category_filter_list,
            key=lambda x: desired_order.index(x[key2].lower()) if x[key2].lower() in desired_order else float('inf')
        )
        for i in sorted_list:
            if i[key2]:
                scheme_category_filter['valuesAllowed']["options"].append(
                    {"api_value": i[key2], "display_value": i[key2].title()})


        account_currency_filter_list = queryset.filter().values(key3).distinct()
        for i in account_currency_filter_list:
            if i[key3]:
                account_currency_filter['valuesAllowed']["options"].append(
                    {"api_value": i[key3], "display_value": i[key3].upper()})

        # retail_account_type_filter_list = queryset.filter().values(key4).distinct()
        # for i in retail_account_type_filter_list:
        #     if i[key4]:
        #         retail_account_type_filter['valuesAllowed']["options"].append(
        #             {"api_value": i[key4], "display_value": i[key4].title()})
        retail_customer_nationality_filter_list = queryset.filter().values(key5).distinct()
        
        for i in retail_customer_nationality_filter_list:
            if i[key5]:
                retail_customer_nationality_filter['valuesAllowed']["options"].append(
                    {"api_value": i[key5], "display_value": i[key5].title()})
                
        # retail_customer_nationality_filter_list = queryset.filter().values(key5).distinct()
        # for i in retail_customer_nationality_filter_list:
        #     if i[key5]:
        #         retail_customer_nationality_filter['valuesAllowed']["options"].append(
        #             {"api_value": i[key5], "display_value": i[key5].title()})

        return {"status": SUCCESS, "result": [
            # account_type_filter,
            scheme_category_filter,
            account_currency_filter,
            retail_customer_nationality_filter,
            # retail_account_type_filter,
            
        ]}

    except RetailProductMapping.DoesNotExist as e:
        logger.exception(f"Exception (fetch_filter_for_retail_products) -> RetailProductMapping.DoesNotExist: {e}")
        raise StandardException(code='ER-P001', status_code=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        logger.exception(f"Exception (Exception) -> RetailProductMapping.DoesNotExist: {e}")
        raise StandardException(code='ER-P001', status_code=status.HTTP_400_BAD_REQUEST)
