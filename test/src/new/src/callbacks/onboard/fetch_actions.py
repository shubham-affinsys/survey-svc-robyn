from rest_framework import status
from rest_framework.response import Response
from rest_framework import serializers
import requests
import logging
import json
from metadata.client import get_journey_conf

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

tenant = "bbmaster"

REMEDIATE_EXCEPTION_QUEUE_ACTIONS = [
    {
        "api_value": "SUBMIT",
        "display_value": "Submit"
    }
]

LC_APPROVAL_QUEUE_ACTIONS = [
    {
        "api_value": "REJECT",
        "display_value": "Reject"
    },
    {
        "api_value": "APPROVE",
        "display_value": "Approve"
    },
    {
        "api_value": "MOVEBACK",
        "display_value": "Make Draft"
    }
]

LC_SIGN_QUEUE_ACTIONS = [
    {
        "api_value": "REJECT",
        "display_value": "Reject"
    },
    {
        "api_value": "APPROVE",
        "display_value": "Approve"
    }
]

LC_REQUEST_QUEUE_ACTIONS = [
    {
        "api_value": "REJECT",
        "display_value": "Reject"
    },
    {
        "api_value": "SUBMIT",
        "display_value": "Submit"
    }
]

LC_DISBURSAL_QUEUE_ACTIONS = [
    {
        "api_value": "REJECT",
        "display_value": "Reject"
    },
    {
        "api_value": "APPROVE",
        "display_value": "Approve"
    },
    {
        "api_value": "MOVEBACK",
        "display_value": "Move Back to Request"
    }
]

# VERIFY_QUEUE_ACTIONS = [
#     {
#         "api_value": "REJECT",
#         "display_value": "Reject"
#     },
#     {
#         "api_value": "REMEDIATION",
#         "display_value": "Send Application for Remediation"
#     },
#     {
#         "api_value": "APPROVE",
#         "display_value": "Approve"
#     }
# ]

VERIFY_REVIEW_QUEUE_ACTIONS = [
    {
        "api_value": "APPROVE",
        "display_value": "Approve"
    },
    {
        "api_value": "REJECT",
        "display_value": "Reject"
    }
]

RBO_REVIEWER_QUEUE_ACTIONS = [
    {
        "api_value": "APPROVE",
        "display_value": "Approve"
    },
    {
        "api_value": "REMEDIATE",
        "display_value": "Send back to Maker"
    }
]

RBO_CHECKER_QUEUE_ACTIONS = [
    {
        "api_value": "REMEDIATE",
        "display_value": "Send back to Maker"
    },
    {
        "api_value": "S2G",
        "display_value": "Send to Governance"
    }
]

GOVERNANCE_ACTIONS = [
    {
        "api_value": "B2C",
        "display_value": "Send to RBO Checker"
    },
    {
        "api_value": "ARCHIVE",
        "display_value": "Mark as complete"
    }
]

queue_action_mappings = {
    "QGOVERNANCE": GOVERNANCE_ACTIONS,
    "QREMEDIATE": REMEDIATE_EXCEPTION_QUEUE_ACTIONS,
    "QEXCEPTION": REMEDIATE_EXCEPTION_QUEUE_ACTIONS,
    "QBUSINESSHEAD": VERIFY_REVIEW_QUEUE_ACTIONS,
    "QCOMPLIANCE": VERIFY_REVIEW_QUEUE_ACTIONS,
    "QREVIEWER": RBO_REVIEWER_QUEUE_ACTIONS,
    "QCHECKER": RBO_CHECKER_QUEUE_ACTIONS,
    "LCAPPROVAL": LC_APPROVAL_QUEUE_ACTIONS,
    "LCSIGN": LC_SIGN_QUEUE_ACTIONS,
    "LCREQUEST": LC_REQUEST_QUEUE_ACTIONS,
    "LCDISBURSAL": LC_DISBURSAL_QUEUE_ACTIONS,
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