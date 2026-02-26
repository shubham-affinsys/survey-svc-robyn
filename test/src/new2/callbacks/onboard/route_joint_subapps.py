import logging
from rest_framework.response import Response
from rest_framework import status
from ...external_api.config.constants import SUCCESS
from onboarding.helpers.v1.application_utils import get_latest_version_application
from onboarding.selectors.get_identity import get_identity
from ...utils.build_subapplications.route_all_joint_subapps import process_subapps



logger = logging.getLogger(__name__)


def callback(request, **kwargs):
    """
    This function handles the routing of joint sub-applications based on the provided request data.
    It processes the application data, retrieves routing entries, and performs the necessary actions
    based on the routing conditions.
    """
    sample_request = {'row_data': {
        'application_reference': '20250623070440327863', 
        'product_name': 'Fanaka Savings', 
        'product_key': 'JT006', 
        'last_modified': '2025-06-23T07:06:41.183101Z', 
        'customer_name': 'HG HJH', 
        'is_saved': 'true', 
        'application_type': 'joint', 
        'created_by': 'harshit_dev', 
        'queue_code': 'QAMEND', 
        'application_status': 'In Progress', 
        'cif': None, 
        'account_number': None
        }, 'queue_id': 'amend_applications', 'action': 'Submit Application'}
    
    data = request.data
    logger.info(f"Request data: {data}")
    internal_reference = data.get('row_data', {}).get('application_reference', '')
    tenant = 'bbmaster'
    identity = get_identity(data=request.headers, cookies=request.COOKIES)

    application_dict = get_latest_version_application(internal_reference=internal_reference, tenant=tenant)
    logger.warning(f"Latest application data: {application_dict}")
    process_subapps(
        headers=request.headers,
        body=data,
        identity=identity,
        application_dict=application_dict,
        action_code='STAFFSUBMIT',
        query_params=request.query_params
    )


    return Response(
        {
            "status": SUCCESS,
            "message": "Routing for joint sub-applications is not implemented yet."
        },
        status=status.HTTP_200_OK
    )