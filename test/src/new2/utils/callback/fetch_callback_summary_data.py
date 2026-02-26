from api.helpers.generic.find_queues import get_queues
import logging

logger = logging.getLogger(__name__)


def fetch_callback_summary_data(path_param: str, headers: dict, identity: dict, query_params) -> dict:
    if path_param == 'loan-management':
        section_type = 'manage_loan'
        path_param = 'manage_loan'
    else:
        section_type = 'na'

    return get_queues(path_param,
                      tenant=identity['tenant'],
                      timestamp_filter={},
                      section_type=section_type)

