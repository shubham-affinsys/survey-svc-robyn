import json
from rest_framework import status
from rest_framework.response import Response
import logging
from onboarding.helpers.v1.subapplication_utils import get_latest_version_subapplication
from onboarding.helpers.v1.application_utils import get_latest_version_application

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
tenant = "bbmaster"


def callback(request, **kwargs):
    logger.debug(f"Request data: {request.data}")
    logger.debug(f"KWARGS: {kwargs}")

    internal_reference = request.data.get("internal_reference", "")
    subapp_dict = get_latest_version_subapplication(internal_reference=internal_reference, tenant=tenant)
    parent_ref = subapp_dict.get("parent_reference")
    logger.debug(f"Subapplication dict: {subapp_dict}")
    application_dict = get_latest_version_application(internal_reference=parent_ref, tenant=tenant)
    logger.debug(f"Application dict: {application_dict}")
    if not application_dict:
        logger.error(f"Application with reference {parent_ref} not found.")
        return Response({"error": "Application not found."}, status=status.HTTP_404_NOT_FOUND)

    res_body = {
        "product_name": subapp_dict.get("product_name"),
        "product_key": subapp_dict.get("product_key"),
        "first_name": application_dict['data']['personal_information']['first_name']['value'],
        "last_name": application_dict['data']['personal_information']['last_name']['value'],
        "email": application_dict['data']['otp_verification']['email_id']['value']
    }

    logger.debug(f"Response body: {res_body}")
    return Response(res_body, status=status.HTTP_200_OK)
