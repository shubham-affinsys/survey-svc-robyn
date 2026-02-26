from requests import request
from onboarding.helpers.v1.product_utils import filter_products_with_statement
from onboarding.models import ProductMapping
from onboarding.helpers.v1.database_misc import generic_filter
import uuid
import logging
import urllib.parse

logger = logging.getLogger(__name__)


def construct_filter_for_products(headers: dict, identity: dict, query_params):
    filters = dict()
    filter_paths = dict()
    data = query_params
    tenant = identity['tenant']
    # if data.get("target"):
    #     # if len(data.get('target', '').split("_")) == 2:
    #         # filters['product_category'] = f"%{data.get('target', '').split('_')[1]}%"
    #         # filter_paths['product_category'] = 'product_metadata->>product_category'
    #     filters['account_type'] = f"%{data.get('target', '').split('_')[0].capitalize()}%"
    #     filter_paths['account_type'] = 'product_metadata->>account_type'
    #     # elif len(data.get('target', '').split("_")) == 1:
    #     #     filters['product_category'] = f'%{data.get("target")}%'
    #     #     filter_paths['product_category'] = 'product_metadata->>product_category'
    
    if tenant:
        filters['tenant'] = tenant
        filter_paths['tenant'] = 'tenant'
    if data.get("product_key"):
        filters['product_key'] = f'{data.get("product_key")}'
        filter_paths['product_key'] = 'product_key'
    if data.get('account_type'):
        filters['account_type'] = f'{data.get("account_type")}'
        filter_paths['account_type'] = 'product_metadata->>account_type'
    if data.get('product_channel'):
        filters['product_channel'] = f'{data.get("product_channel")}'
        filter_paths['product_channel'] = 'product_channel'
    if data.get('retail_account_category'):
        filters['retail_account_category'] = f'{data.get("retail_account_category")}'
        filter_paths['retail_account_category'] = 'product_metadata->>retail_account_category'
    if data.get('account_currency'):
        filters['account_currency'] = f'{data.get("account_currency")}'
        filter_paths['account_currency'] = 'product_metadata->>account_currency'
    if data.get('customer_nationality'):
        initial_string = data.get("customer_nationality")
        urllib.parse.unquote(initial_string)
        filters['customer_nationality'] = f'{urllib.parse.unquote(initial_string)}'
        filter_paths['customer_nationality'] = 'product_metadata->>customer_nationality'

    return filters, filter_paths

def bools_to_strings(data):
    """
    Recursively convert Python booleans in a dict/list to strings "True"/"False".
    """
    if isinstance(data, dict):
        return {k: bools_to_strings(v) for k, v in data.items()}
    elif isinstance(data, list):
        return [bools_to_strings(i) for i in data]
    elif isinstance(data, bool):
        return "True" if data else "False"
    else:
        return data


def transform_accounting_entries(entries: list):
    """
    Transform raw accounting entries into grouped debit/credit definitions.

    :param entries: list of accounting entry dicts
    :return: list of transformed debit/credit grouped dicts
    """
    if not entries or not isinstance(entries, list):
        return []

    grouped = {}

    for entry in entries:
        if not isinstance(entry, dict):
            continue

        event = entry.get("event")
        event_label = entry.get("event_label")
        rec_no = entry.get("rec_no")
        tenant = entry.get("tenant")
        location = entry.get("location")
        location_label = entry.get("location_label")
        txn_code = entry.get("transaction_code")
        txn_component = entry.get("transaction_component")
        txn_component_label = entry.get("transaction_component_label")
        account = entry.get("account")
        cc_code = entry.get("cc_code")
        basis_amount = entry.get("basis_amount")
        basis_amount_label = entry.get("basis_amount_label")    
        account_label = entry.get("account_label")
        dc_index = (entry.get("debit_credit_index") or "").upper()

        # Skip if critical fields are missing
        if not (event and rec_no and account and dc_index):
            continue

        key = (event, rec_no, txn_code, txn_component)

        if key not in grouped:
            grouped[key] = {
                "event": event,
                "event_label": event_label,
                "rec_no": rec_no,
                "tenant": tenant,
                "location": location,
                "location_label": location_label,
                "transaction_code": txn_code,
                "transaction_component": txn_component,
                "transaction_component_label": txn_component_label,
                "is_active": entry.get("is_active"),
                "customer_alert": entry.get("customer_alert"),
                "cc_code": cc_code,
                "basis_amount": basis_amount,
                "basis_amount_label": basis_amount_label,
                "debit_credit_index": dc_index, 
                "debit_account": None,
                "credit_account": None,
                "debit_account_label": None,  
                "credit_account_label": None
            }

        if dc_index == "D":
            grouped[key]["debit_account"] = account
            grouped[key]["debit_account_label"] = account_label
        elif dc_index == "C":
            grouped[key]["credit_account"] = account
            grouped[key]["credit_account_label"] = account_label

    return list(grouped.values())


def filter_products(headers: dict, identity: dict, query_params: dict):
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
        "product_metadata": "product_metadata",
        "status": "product_metadata->>status"
    }
    filters, filter_paths = construct_filter_for_products(headers=headers,
                                                          identity=identity,
                                                          query_params=query_params
                                                          )
    logger.info(f"Filters are : {filters}")
    logger.info(f"Filters paths are : {filter_paths}")

    order_by = {
        "id": "desc"
    }

    a = generic_filter(model=ProductMapping,selectables=selectables,
                                             filters=filters,
                                             filter_paths=filter_paths,
                                             order_by= order_by
                                             )
    products = filter_products_with_statement(a, identity['tenant'])

    if not products or not isinstance(products, list):
        return []

    for product in products:
        if (
            isinstance(product, dict)
            and "product_metadata" in product
            and isinstance(product["product_metadata"], dict)
        ):
            entries = product["product_metadata"].get("accounting_entry_definitions_db")
            if isinstance(entries, list):
                product["product_metadata"]["accounting_entry_definitions"] = (
                    transform_accounting_entries(entries)
                )
            product["product_metadata"] = bools_to_strings(product["product_metadata"])
        
            for key in ["product_icon_path", "product_channel", "scheme_description", "documents_required", "key_fact_path"]:
                if key == "scheme_description": 
                    raw_features = product.get(key, {}).get("features", [])
                    transformed_features = [{"feature": f} for f in raw_features if isinstance(f, str)]
                    product["product_metadata"]["features"] = transformed_features
                    
                if key in product:
                    product["product_metadata"][key] = product[key]
            
    # product_keys = [p.get("product_key") for p in products if "product_key" in p]

    return products

