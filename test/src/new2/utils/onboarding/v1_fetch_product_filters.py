import logging
from rest_framework import status
from lib.exception_handling import StandardException
from onboarding.helpers.v1.product_utils import filter_products_with_statement
from onboarding.helpers.v1.product_utils import construct_product_query_with_filters

logger = logging.getLogger(__name__)


def construct_filter_for_products(header: dict, identity: dict, query_params: dict):
    filters = dict()
    filter_paths = dict()
    tenant = identity['tenant']
    if tenant:
        filters['tenant'] = tenant
        filter_paths['tenant'] = 'tenant'

    return filters, filter_paths


def fetch_product_filters(headers: dict, identity: dict, query_params: dict):
    logger.info(f"++++++++++++++++++++++++++++++Reached Product Filter++++++++++++++++++++++++++")
    key1 = "customer_type"
    key2 = "loan_type"

    customer_type_filter = {"id": key1,
                            "type": "radio",
                            "label": "Customer Type",
                            "defaultValue": '',
                            "valuesAllowed": {
                                "type": "static",
                                "fetchOptions": False,
                                "options": []
                            }
                            }

    loan_type_filter = {"id": key2,
                        "type": "radio",
                        "label": "Loan Type",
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
            "account_currency": "product_metadata->>account_currency",
            "product_metadata": "product_metadata",
            "customer_nationality": "product_metadata->>customer_nationality",
            "customer_type": "product_metadata->>customer_type",
            "loan_type": "product_metadata->>loan_type",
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

        customer_type_filter_list = {i[key1] for i in prods if i.get(key1)}
        loan_type_filter_list = {i[key2] for i in prods if i.get(key2)}

        for i in customer_type_filter_list:
            customer_type_filter['valuesAllowed']["options"].append(
                {"api_value": i, "display_value": i.upper()}
            )
        for i in loan_type_filter_list:
            loan_type_filter['valuesAllowed']["options"].append(
                {"api_value": i, "display_value": i.upper()}
            )

        return [
            customer_type_filter,
            loan_type_filter
        ]

    except Exception as e:
        logger.exception(f"Exception (Exception) -> {e}")
        raise StandardException(code='ER-P001', status_code=status.HTTP_400_BAD_REQUEST)
