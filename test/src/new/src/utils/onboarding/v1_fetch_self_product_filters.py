import logging
from rest_framework import status
from lib.exception_handling import StandardException
from onboarding.helpers.v1.product_utils import filter_products_with_statement
from onboarding.helpers.v1.product_utils import construct_product_query_with_filters
from ...external_api.config.constants import SUCCESS

logger = logging.getLogger(__name__)

try:
    from ...external_api.config.journey_config import CELERY_TASK_TENANT
except Exception as e:
    CELERY_TASK_TENANT = "mashreqdemo"
    print(e)


def construct_filter_for_products(header: dict, identity: dict, query_params: dict):
    filters = dict()
    filter_paths = dict()
    tenant = identity['tenant']
    if tenant:
        filters['tenant'] = tenant
        filter_paths['tenant'] = 'tenant'

    return filters, filter_paths


def fetch_self_product_filters(headers: dict, identity: dict, query_params: dict):
    """
    The fetch_filter_for_retail_products function is used to fetch the filter for retail products.
    The function accepts onboarding channel as an argument and returns a list of filters.

    :param onboarding_channel:str: Fetch the filter for a particular onboarding channel
    :return: The list of filters for the retail product
    """
    logger.info(f"++++++++++++++++++++++++++++++Reached Product Filter++++++++++++++++++++++++++")
    key1 = "account_type"
    key2 = "retail_account_category"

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

    try:
        selectables = {
            "id": "id",
            "tenant": "tenant",
            "product_key": "product_key",
            "product_name": "product_name",
            "product_channel": "product_channel",
            "scheme_type": "product_metadata->>scheme_type",
            "account_type": "product_metadata->>account_type",
            "retail_account_category": "product_metadata->>retail_account_category",
            "retail_account_type": "product_metadata->>retail_account_type",
            "modes": "product_metadata->>modes",
            "product_metadata": "product_metadata"
        }

        filters, filter_paths = construct_filter_for_products(header=headers,
                                                              identity=identity,
                                                              query_params=query_params)

        logger.info(f"filters are {filters}")
        logger.info(f"filter paths are {filter_paths}")

        a = construct_product_query_with_filters(selectables=selectables,
                                                 filters=filters,
                                                 filter_paths=filter_paths
                                                 )
        prods = filter_products_with_statement(a, identity['tenant'])

        logger.info(f"Products are {prods}")
        logger.info(f"Products type is  {type(prods)}")

        account_type_filter_list = {i[key1] for i in prods if i.get(key1)}
        scheme_category_filter_list = {i[key2] for i in prods if i.get(key2)}

        for i in account_type_filter_list:
            account_type_filter['valuesAllowed']["options"].append(
                {"api_value": i, "display_value": i.title()}
            )
        desired_order = ["savings", "loan"]
        sorted_list = sorted(
            scheme_category_filter_list,
            key=lambda x: desired_order.index(x.lower()) if x.lower() in desired_order else float('inf')
        )
        for i in sorted_list:
            scheme_category_filter['valuesAllowed']["options"].append(
                {"api_value": i, "display_value": i.title()}
            )

        return [
            account_type_filter,
            scheme_category_filter
        ]
    except Exception as e:
        logger.exception(f"Exception (Exception) -> RetailProductMapping.DoesNotExist: {e}")
        raise StandardException(code='ER-P001', status_code=status.HTTP_400_BAD_REQUEST)
