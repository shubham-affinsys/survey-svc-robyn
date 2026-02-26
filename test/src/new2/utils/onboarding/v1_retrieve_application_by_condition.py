import copy
import json
from onboarding.helpers.v1.product_utils import retrieve_product_helper
from onboarding.helpers.v1.application_utils import get_latest_version_application
from onboarding.helpers.v1.generic.file_retrieve_helper import get_pre_signed_url_from_url
from onboarding.helpers.v1.application_utils import retrieve_application_comments
from lib.exception_handling import StandardException
from rest_framework import status

import logging

logger = logging.getLogger(__name__)


def retrieve_application_by_condition(body: dict, headers: dict, identity: dict, query_params: dict) -> dict:
    try:
        tenant = identity['tenant']
        internal_reference = body.get("row_data", {}).get("application_reference", "")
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
            product_data = retrieve_product_helper(product_key=product_key, tenant=identity['tenant'])

            if not common_data:
                logger.info(f"Common Data Found Empty")
                common_data = {}

            if isinstance(form_data, str):
                form_data = json.loads(form_data)

            if form_data:
                table_data = copy.deepcopy(form_data)

                # logger.info(f"Table Data : {table_data}")
                for screen_name, value in table_data.items():
                    data = table_data[screen_name]
                    for k, val in data.items():
                        # logger.info(f"Key: {k} Value: {val}")

                        if k.endswith('base64') or k.endswith('url'):
                            logger.info("---------------------------Getting Pre Signed URL----------------------------")
                            table_data[screen_name][k]['value'] = get_pre_signed_url_from_url(
                                url=data[k]['value']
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
                }

    except Exception as e:
        logger.exception(f"Unhandled Exception Occurred: {e}")
        raise StandardException(code='ER-0016', status_code=status.HTTP_400_BAD_REQUEST)

