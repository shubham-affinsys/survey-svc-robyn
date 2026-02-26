import logging
from .util_construct_query_for_application_files import construct_query_for_application_files

logger = logging.getLogger(__name__)


def download_all_files_link(headers: dict, identity: dict, query_params: dict, body: dict):
    try:
        data_to_query = {
            "internal_reference": body['internal_reference']
        }
        statement = construct_query_for_application_files(data=data_to_query, identity=identity)
        #todo zip logic
    except AttributeError as e:
        logger.exception(f"Exception (construct_query_for_application_files) -> : Unhandled AttributeError : {e}")
        raise e
    except Exception as e:
        logger.exception(f"Exception (construct_query_for_application_files) -> : Unhandled Exception : {e}")
        raise e
