from routing.utils import generic_filter
from onboarding.helpers.v1.subapplication_utils import get_latest_version_subapplication
from onboarding.models import SubapplicationAuditComments
from onboarding.helpers.v1.subapplication_utils import filter_subapplication_data_by_statement

import logging
logger = logging.getLogger(__name__)

def construct_filter_for_queue(headers: dict, identity: dict, query_params, version_no):
    filters = dict()
    filter_paths = dict()
    data = query_params
    tenant = identity['tenant']
    if tenant:
        filters['tenant'] = tenant
        filter_paths['tenant'] = 'tenant'

    if data.get("internal_reference"):
        filters['internal_reference'] = f'{data.get("internal_reference")}'
        filter_paths['internal_reference'] = 'internal_reference'
    if data.get("created_by"):
        filters['created_by'] = f'{data.get("created_by")}'
        filter_paths['created_by'] = 'created_by'

    filters['version_no'] = version_no
    filter_paths['version_no'] = 'version_no'

    return filters, filter_paths

def fetch_subapplication_comments(headers: dict, identity: dict, query_params: dict):
    selectables = {
        "id": "id",
        "tenant": "tenant",
        "internal_reference": "internal_reference",
        "version_no": "version_no",
        "comments": "comments",
        "created_by": "created_by",
        "action_code": "action_code",
        "create_timestamp": "create_timestamp",
    }
    internal_reference = query_params.get("internal_reference", "")
    if internal_reference:
        latest_application_object = get_latest_version_subapplication(internal_reference=internal_reference,
                                                                   tenant=identity['tenant'])
        version_no = latest_application_object['version_no']
        filters, filter_paths = construct_filter_for_queue(headers=headers,
                                                           identity=identity,
                                                           query_params=query_params,
                                                           version_no=version_no
                                                           )
        logger.warning(f"Query is  : {filters}, : {filter_paths} : {selectables}")
        query = generic_filter(selectables=selectables, filters=filters, filter_paths=filter_paths, model=SubapplicationAuditComments)
        b = filter_subapplication_data_by_statement(query, tenant=identity['tenant'])
        return b