from onboarding.helpers.v1.product_utils import filter_products_with_statement
from onboarding.helpers.v1.product_utils import construct_product_query_with_filters
import logging

logger = logging.getLogger(__name__)


def construct_filter_for_products(headers: dict, identity: dict, query_params):
    filters = dict()
    filter_paths = dict()
    data = query_params
    tenant = identity['tenant']
    if tenant:
        filters['tenant'] = tenant
        filter_paths['tenant'] = 'tenant'
    if data.get("product_category"):
        filters['product_category'] = f'%{data.get("product_category")}%'
        filter_paths['product_category'] = 'product_metadata->>product_category'
    if data.get("product_key"):
        filters['product_key'] = f'{data.get("product_key")}'
        filter_paths['product_key'] = 'product_key'
    if data.get("retail_account_category"):
        filters['retail_account_category'] = f'{data.get("retail_account_category")}'
        filter_paths['retail_account_category'] = 'product_metadata->>retail_account_category'
    if data.get('product_channel'):
        filters['product_channel'] = f'{data.get("product_channel")}'
        filter_paths['product_channel'] = 'product_channel'

    return filters, filter_paths


def self_filter_products(headers: dict, identity: dict, query_params: dict):
    selectables = {
        "id": "id",
        "tenant": "tenant",
        "product_key": "product_key",
        "product_name": "product_name",
        "product_icon_path": "product_icon_path",
        "product_channel": "product_channel",
        "scheme_description": "scheme_description",
        "documents_required": "documents_required",
        "key_fact_path": "key_fact_path",
        "applicable_gender": "product_metadata->>applicable_gender",
        "scheme_code": "product_metadata->>scheme_code",
        "scheme_type": "product_metadata->>scheme_type",
        "gl_subhead_code": "product_metadata->>gl_subhead_code",
        "customer_nationality": "product_metadata->>customer_nationality",
        "account_currency": "product_metadata->>account_currency",
        "annual_income": "product_metadata->>annual_income",
        "account_type": "product_metadata->>account_type",
        "retail_account_category": "product_metadata->>retail_account_category",
        "retail_account_type": "product_metadata->>retail_account_type",
        "modes": "product_metadata->>modes",
        "product_category": "product_metadata->>product_category",
        "product_metadata": "product_metadata"
    }
    filters, filter_paths = construct_filter_for_products(headers=headers,
                                                          identity=identity,
                                                          query_params=query_params
                                                          )
    logger.info(f"Filters are : {filters}")
    logger.info(f"Filters paths are : {filter_paths}")

    a = construct_product_query_with_filters(selectables=selectables,
                                             filters=filters,
                                             filter_paths=filter_paths
                                             )
    b = filter_products_with_statement(a, identity['tenant'])

    return b
