from rest_framework import status
from rest_framework.response import Response
from rest_framework import serializers
import requests
import logging
import json
from metadata.client import get_journey_conf

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

tenant = "mashreqdemo"

VERIFY_QUEUE_ACTIONS = [
    {
        "api_value": "REJECT",
        "display_value": "Reject"
    },
    {
        "api_value": "REMEDIATION",
        "display_value": "Send Application for Remediation"
    },
    {
        "api_value": "APPROVE",
        "display_value": "Approve"
    }
]

REVIEW_QUEUE_ACTIONS = [
    {
        "api_value": "APPROVE",
        "display_value": "Approve"
    },
    {
        "api_value": "REJECT",
        "display_value": "Reject"
    }
]

APPROVE_QUEUE_ACTIONS = [
    {
        "api_value": "APPROVE",
        "display_value": "Approve"
    },
    {
        "api_value": "REJECT",
        "display_value": "Reject"
    }
]

EXCEPTION_QUEUE_ACTIONS = [
    {
        "api_value": "SUMBIT",
        "display_value": "Manual Update Done"
    },
    {
        "api_value": "VERIFY",
        "display_value": "Activate Account"
    }
]

queue_action_mappings = {
    "QVERIFY": VERIFY_QUEUE_ACTIONS,
    "QEXCEPTION" : EXCEPTION_QUEUE_ACTIONS,
    "QAPPROVE" : APPROVE_QUEUE_ACTIONS,
    "QREVIEW": REVIEW_QUEUE_ACTIONS
}

def callback(request, **kwargs):
    logger.debug(f"Request data: {request.data}")
    logger.debug(f"KWARGS: {kwargs}")

    if 'queue_code' in request.data:
        queue_code = request.data['queue_code']

        if queue_code in queue_action_mappings:
            actions = queue_action_mappings[queue_code]

            response_data = {
                "status": "success",
                "queue_code": queue_code,
                "actions": actions
            }
            logger.debug(f"Response data: {response_data}")
            return Response(response_data, status=status.HTTP_200_OK)
        else:
            logger.warning(f"Queue code '{queue_code}' not found in mappings.")
            return Response(
                {"status": "error", "message": f"Queue code '{queue_code}' not found in mappings."},
                status=status.HTTP_400_BAD_REQUEST
            )
    else:
        logger.warning("Invalid data received or missing 'queue_code'.")
        return Response(
            {"status": "error", "message": "Invalid input or missing 'queue_code'."},
            status=status.HTTP_400_BAD_REQUEST
        )
    logger.debug(f"Request data: {request.data}")
    logger.debug(f"KWARGS: {kwargs}")

    if 'queue_code' in request.data: 
        serializer = request.data
        return Response({"status": "success", "data": serializer}, status=status.HTTP_200_OK)
    else:
        logger.warning("Invalid data received or condition not met.")
        return Response({"status": "error", "message": "Invalid input or condition not matched"}, status=status.HTTP_400_BAD_REQUEST)