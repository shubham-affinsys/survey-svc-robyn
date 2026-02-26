from onboarding.helpers.v1.subapplication_utils import construct_subapplication_query_with_advanced_filters
from onboarding.helpers.v1.subapplication_utils import filter_subapplication_data_by_statement
from .param_queue_code_mapping import getQueueCodeFromParam
from ..product_mapping.populate_process_config import populate_process_config
import logging

logger = logging.getLogger(__name__)


def construct_filter_for_queue(path_param: str, headers: dict, identity: dict, query_params):
    filters = dict()
    filter_paths = dict()
    data = query_params
    tenant = identity['tenant']
    request_by_uuid = identity['request_by_uuid']
    provider = identity['provider']
    request_offset = identity.get('offset')
    query = dict()
    # branch = get_branches_list(request_by_uuid, provider, tenant)
    # query['customer_type'] = customer_type
    # query['present_at_branch_code__in'] = branch
    if tenant:
        filters['tenant'] = tenant
        filter_paths['tenant'] = 'tenant'
    # todo add more queue codes
    if path_param == 'subapplications':
        filters['queue_code'] = 'SUBAPPLICATIONS'
        filter_paths["queue_code"] = 'queue_code'
    elif path_param.startswith('joint'):
        filters['application_type'] = 'joint'
        filter_paths['application_type'] = 'application_type'
        queue_code = getQueueCodeFromParam(path_param=path_param)
        logger.info(f"Queue code for joint application is: {queue_code}")
        if queue_code:
            filters["queue_code"] = queue_code
            filter_paths['queue_code'] = 'queue_code'
    elif path_param.startswith('loan_contract'):
        filters['application_type'] = 'loan_contract'
        filter_paths['application_type'] = 'application_type'
        if not path_param.endswith('all'):
            queue_code = getQueueCodeFromParam(path_param=path_param)
            logger.info(f"Queue code for loan contract is: {queue_code}")
            if queue_code:
                filters["queue_code"] = queue_code
                filter_paths['queue_code'] = 'queue_code'

            # if path_param.startswith("corporate"):
    #     filters['application_type'] = 'Corporate'
    #     filter_paths['application_type'] = 'application_type'
    #     if path_param.endswith('amend'):
    #         filters['queue_code'] = 'QAMEND'
    #         filter_paths['queue_code'] = 'queue_code'
    #     if path_param.endswith('approve'):
    #         filters['queue_code'] = 'QAPPROVE'
    #         filter_paths['queue_code'] = 'queue_code'
    #     if path_param.endswith('exception'):
    #         filters['queue_code'] = 'QEXCEPTION'
    #         filter_paths['queue_code'] = 'queue_code'
    #     if path_param.endswith('remediation'):
    #         filters['queue_code'] = 'QREMEDIATE'
    #         filter_paths['queue_code'] = 'queue_code'
    #     if path_param.endswith('review'):
    #         filters['queue_code'] = 'QREVIEW'
    #         filter_paths['queue_code'] = 'queue_code'
    #     if path_param.endswith('verify'):
    #         filters['queue_code'] = 'QVERIFY'
    #         filter_paths['queue_code'] = 'queue_code'
    # else:
    #     filters['application_type'] = 'Retail'
    #     filter_paths['application_type'] = 'application_type'
    #     if path_param == 'amend':
    #         filters['queue_code'] = 'QAMEND'
    #         filter_paths['queue_code'] = 'queue_code'
    #     if path_param == 'approve':
    #         filters['queue_code'] = 'QAPPROVE'
    #         filter_paths['queue_code'] = 'queue_code'
    #     if path_param == 'exception':
    #         filters['queue_code'] = 'QEXCEPTION'
    #         filter_paths['queue_code'] = 'queue_code'
    #     if path_param == 'remediation':
    #         filters['queue_code'] = 'QREMEDIATE'
    #         filter_paths['queue_code'] = 'queue_code'
    #     if path_param == 'review':
    #         filters['queue_code'] = 'QREVIEW'
    #         filter_paths['queue_code'] = 'queue_code'
    #     if path_param == 'verify':
    #         filters['queue_code'] = 'QVERIFY'
    #         filter_paths['queue_code'] = 'queue_code'

    if data.get("internal_reference"):
        filters['internal_reference'] = f'%{data.get("internal_reference")}%'
        filter_paths['internal_reference'] = 'internal_reference'
    if data.get("parent_reference"):
        filters['parent_reference'] = f'%{data.get("parent_reference")}%'
        filter_paths['parent_reference'] = 'parent_reference'
    if data.get("external_reference"):
        filters['external_reference'] = f'%{data.get("external_reference")}%'
        filter_paths['external_reference'] = 'external_reference'
    # if data.get("created_by"):
    #     filters['created_by'] = f'%{data.get("created_by")}%'
    #     filter_paths['created_by'] = 'created_by'
    # if data.get("last_modified_by"):
    #     filters['last_modified_by'] = f'%{data.get("last_modified_by")}%'
    #     filter_paths['last_modified_by'] = 'created_by'
    if data.get("submit_by"):
        filters['submit_by'] = f'%{data.get("submit_by")}%'
        filter_paths['submit_by'] = 'submit_by'
    if data.get("rejected_by"):
        filters['rejected_by'] = f'%{data.get("rejected_by")}%'
        filter_paths['rejected_by'] = 'rejected_by'
    if data.get("discarded_by"):
        filters['discarded_by'] = f'%{data.get("discarded_by")}%'
        filter_paths['discarded_by'] = 'discarded_by'
    if data.get("queue_name"):
        filters['queue_name'] = f'%{data.get("queue_name")}%'
        filter_paths['queue_name'] = 'queue_name'
    if data.get("first_name"):
        filters['first_name'] = f'%{data.get("first_name")}%'
        filter_paths['first_name'] = 'additional_keys->>first_name'
    if data.get("middle_name"):
        filters['middle_name'] = f'%{data.get("middle_name")}%'
        filter_paths['middle_name'] = 'additional_keys->>middle_name'
    if data.get("last_name"):
        filters['last_name'] = f'%{data.get("last_name")}%'
        filter_paths['last_name'] = 'additional_keys->>last_name'
    if data.get("primary_contact_number"):
        filters['primary_contact_number'] = f'%{data.get("primary_contact_number")}%'
        filter_paths['primary_contact_number'] = 'primary_contact_number'
    if data.get("primary_email_address"):
        filters['primary_email_address'] = f'%{data.get("primary_email_address")}%'
        filter_paths['primary_email_address'] = 'primary_email_address'
    if data.get("product_key"):
        filters['product_key'] = f'%{data.get("product_key")}%'
        filter_paths['product_key'] = 'product_key'
    if data.get("product_name"):
        filters['product_name'] = f'%{data.get("product_name")}%'
        filter_paths['product_name'] = 'product_name'
    if data.get("onboarding_channel"):
        filters['onboarding_channel'] = f'%{data.get("onboarding_channel")}%'
        filter_paths['onboarding_channel'] = 'onboarding_channel'
    if data.get("customer_name"):
        filters['customer_name'] = f'%{data.get("customer_name")}%'
        filter_paths['customer_name'] = 'additional_keys->>customer_name'

    return filters, filter_paths


def list_subapplication_by_queue(path_param: str, headers: dict, identity: dict, query_params) -> dict:
    selectables = {
        "application_reference": "internal_reference",
        "parent_reference": "parent_reference",
        "product_name": "product_name",
        "last_modified": "last_action_perform_timestamp",
        "customer_name": "additional_keys->>customer_name",
        "applicant_type": "additional_keys->>applicant_type",
        "customer_type": "customer_type",
        "created_by": "create_by",
        "queue_code": "queue_code",
        "application_status": "queue_name",
        "cif": "additional_keys->>cif",
        "account_number": "additional_keys->>account_num1"
    }

    order_by = {
        "last_action_perform_timestamp": "desc",  # Exact match on tenant
    }

    filters, filter_paths = construct_filter_for_queue(path_param=path_param,
                                                       headers=headers,
                                                       identity=identity,
                                                       query_params=query_params
                                                       )
    logger.info(f"Filters are : {filters}")
    logger.info(f"Filters paths are : {filter_paths}")

    # populate_process_config(tenant=identity['tenant'])

    a = construct_subapplication_query_with_advanced_filters(selectables=selectables,
                                                             filters=filters,
                                                             filter_paths=filter_paths,
                                                             order_by=order_by
                                                             )
    b = filter_subapplication_data_by_statement(a, identity['tenant'])

    return {"result": b, "no_pagination": False}
