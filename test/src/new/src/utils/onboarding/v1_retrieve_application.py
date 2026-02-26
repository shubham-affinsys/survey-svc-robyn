import copy
import json
from onboarding.helpers.v1.application_utils import get_application_latest_version
from onboarding.helpers.v1.application_utils import get_latest_version_application
from onboarding.helpers.v1.generic.file_retrieve_helper import get_pre_signed_url_from_url
from onboarding.helpers.v1.application_utils import retrieve_application_comments
from lib.exception_handling import StandardException
from rest_framework import status

import logging

logger = logging.getLogger(__name__)


def retrieve_application(internal_reference: str, headers: dict, identity: dict, query_params: dict) -> dict:
    try:
        tenant = identity['tenant']
        application_data = get_latest_version_application(internal_reference=internal_reference,
                                                          tenant=identity['tenant'])
        # comments = retrieve_application_comments(internal_reference=internal_reference,
        #                                          version_no=application_data["version_no"],
        #                                          tenant=tenant)
        logger.info(f"Application Data : {application_data}")

        if application_data:
            form_data = application_data['data']
            common_data = application_data['common_data']
            queue_code = application_data.get('queue_code', "")
            product_key = application_data['product_key']
            if not common_data:
                logger.info(f"Common Data Found Empty")
                common_data = {}

            product_data = {}

            if isinstance(form_data, str):
                form_data = json.loads(form_data)

            if form_data:
                table_data = copy.deepcopy(form_data)
                for k, val in table_data.items():
                    if k.endswith('base64') or k.endswith('url'):
                        logger.info("---------------------------Getting Pre Signed URL----------------------------")
                        table_data[k]['value'] = get_pre_signed_url_from_url(
                            url=table_data[k]['value']
                        )
            else:
                logger.info(f"Form Data Found Empty")
                table_data = {}
                common_data = {}
                product_data = {}
        else:
            logger.info(f"Form Data Found Empty")
            table_data = {}
            common_data = {}
            product_data = {}

        return {"autofill_data": table_data,
                "common_data": common_data,
                "product_data": product_data,
                "queue_code": queue_code,
                # "comments": comments
                }

    except Exception as e:
        logger.exception(f"Unhandled Exception Occurred: {e}")
        raise StandardException(code='ER-0016', status_code=status.HTTP_400_BAD_REQUEST)
