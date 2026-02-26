import json
from rest_framework import status
from lib.exception_handling import StandardException
from s3client.s3lib import S3Client
from onboarding.helpers.v1.subapplication_utils import get_latest_version_subapplication

import logging

logger = logging.getLogger(__name__)
from ...external_api.config.constants import SUCCESS

boto_client = S3Client()


def fetch_subapplication_factors(headers: dict, identity: dict, query_params: dict) -> dict:
    try:
        internal_referece = query_params.get('internal_reference')
        tenant = identity['tenant']
        application_data = get_latest_version_subapplication(internal_reference=internal_referece, tenant=tenant)
        if application_data:
            additional_data = application_data['additional_data']
            risk_rating_mapping = {
                'High Risk': 'High',
                'Low Risk': 'Low',
                'Medium Risk': 'Medium',
                'Extreme Risk': 'Extreme High'
            }
            clarify_check_result = additional_data.get('clarify_check_result', {})
            pep_hit = "Yes" if clarify_check_result.get('pep', False) else "No"
            adversemedia_hit = "Yes" if clarify_check_result.get('adverseMedia', False) else "No"
            screeningStatus_hit = "Yes" if clarify_check_result.get('screeningStatus', False) else "No"

            initial_risk_rating = additional_data.get('risk_return_object', {}).get('value', {}).get(
                'final_risk_rating', "")
            risk_rating = risk_rating_mapping.get(initial_risk_rating, "")
            iprs_verification_status = "Verified" if additional_data.get('iprs_check', {}) else "Verification Failed"
            kra_verification_status = "Verified" if additional_data.get('kra_details', {}).get('kra_check',
                                                                                               '') else "Verification Failed"

            result = [
                {"pep_hit": pep_hit},
                {"adversemedia_hit": adversemedia_hit},
                {"screeningStatus_hit": screeningStatus_hit},
                {"risk_rating": risk_rating},
                {"iprs_verification_status": iprs_verification_status},
                {"kra_verification_status": kra_verification_status}
            ]

            return {"status": SUCCESS, "result": result}
        else:
            raise StandardException("Application not found", status.HTTP_404_NOT_FOUND)

    except ValueError as e:
        logger.exception(f" Exception Occured (get_application_factor_rt) : ValueError : {e}")
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)

    except Exception as e:
        logger.exception(f" Exception Occured  (get_application_factor_rt) : Unhandled Exception : {e}")
        raise StandardException(code='ER-9999', status_code=status.HTTP_400_BAD_REQUEST)
